"""Validate an isolated executor's reads against its frozen inputs and extract input usage."""
import argparse
import hashlib
import json
import re
from pathlib import Path


def read_run(log, packet):
    manifest=json.loads((packet/'manifest.json').read_bytes())
    tool_calls, returned, model, meters, finals = [], [], [], [], []
    for line in log.open(encoding='utf-8'):
        item=json.loads(line)
        obj=item['payload']
        kind=obj.get('type')
        if item['type']=='turn_context':
            model.append((obj.get('model'),obj.get('effort')))
        if item['type']=='response_item':
            if kind in ('custom_tool_call','function_call'):
                tool_calls.append((obj.get('name'),obj.get('input','')))
            elif kind=='custom_tool_call_output':
                returned.append([block['text'] for block in obj['output'] if block.get('type')=='input_text'])
            elif kind=='message' and obj.get('role')=='assistant' and obj.get('phase')=='final_answer':
                finals.append(''.join(b['text'] for b in obj.get('content',[]) if 'text' in b))
        if item['type']=='event_msg' and kind=='token_count' and obj.get('info'):
            data=obj['info']
            usage=data['total_token_usage']
            if not meters or usage!=meters[-1]['total']:
                meters.append(dict(total=usage,last=data.get('last_token_usage',{})))
        if item['type']=='event_msg' and kind=='task_complete' and obj.get('last_agent_message'):
            finals.append(obj['last_agent_message'])
    if len(model)!=1 or len(tool_calls)!=6 or len(returned)!=6:
        raise ValueError(f'unmatched run: {model}, tools={len(tool_calls)}, results={len(returned)}')
    materials=[]
    for i,((name,call),blocks,chunk) in enumerate(zip(tool_calls,returned,manifest['chunks']),1):
        source=(packet/f'{i}.md').read_bytes()
        body=source.decode()
        if name!='exec' or f'{packet.name}/{i}.md' not in call or len(blocks)!=2:
            raise ValueError(f'unexpected read {i}')
        if blocks[1].replace('\r\n','\n').rstrip()!=body.rstrip() or hashlib.sha256(source).hexdigest()!=chunk['sha256']:
            raise ValueError(f'input truncated or corrupted: {i}')
        materials.append(chunk['sha256'])
    if not finals or len(meters)!=7:
        raise ValueError('missing completed answer or usage')
    answer=finals[-1]
    if re.findall(r'^##\s+(C\d{2})\b',answer,re.M)!=[f'C{i:02}' for i in range(1,16)]:
        raise ValueError('incomplete case set')
    actual=meters[-1]['total']
    if not 0<=actual['cached_input_tokens']<=actual['input_tokens']:
        raise ValueError('invalid input meter')
    evidence=dict(model=model[0][0],effort=model[0][1],independent_reads=len(returned),
                  common_questions_sha256=manifest['common_questions_sha256'],
                  injected_material_sha256=materials,input_tokens=actual['input_tokens'],
                  cached_input_tokens=actual['cached_input_tokens'],
                  uncached_input_tokens=actual['input_tokens']-actual['cached_input_tokens'],
                  first_request_input=meters[0]['total']['input_tokens'],
                  cumulative_input=[m['total']['input_tokens'] for m in meters])
    return answer,evidence


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ('log','packet','output_directory'):
        p.add_argument(arg,type=Path)
    args=p.parse_args()
    answer,evidence=read_run(args.log,args.packet)
    args.output_directory.mkdir(parents=True,exist_ok=True)
    (args.output_directory/'answers.md').write_text(answer.strip()+'\n',encoding='utf-8',newline='\n')
    (args.output_directory/'usage.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(evidence)
