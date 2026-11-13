#!/usr/bin/env python3
"""Generate labelled synthetic review material; contains no recorded speech."""
import argparse
import array
import hashlib
import json
import math
from pathlib import Path
import wave
from build_review import build


def create(folder, language="zh-CN"):
    if language not in ("zh-CN", "en"):
        raise ValueError("Supported demo languages: zh-CN, en")
    folder.mkdir(parents=True, exist_ok=True)
    if any((folder/name).exists() for name in ('original.wav','edited.wav','manifest.json','review.html')):
        raise ValueError('Demo output already exists; use a fresh directory')
    rate=8000
    samples=array.array('h', (0 if 2 <= n/rate < 4 else int(2400*math.sin(2*math.pi*(220+int(n/rate/2)*110)*n/rate)) for n in range(12*rate)))
    edited=array.array('h')
    for start,end in [(0,2.5),(6,8),(4,6),(8,10),(11,12)]:
        edited.extend(samples[int(start*rate):int(end*rate)])
    media=[]
    for name,values in [('original',samples),('edited',edited)]:
        p=folder/(name+'.wav')
        with wave.open(str(p),'wb') as f:
            f.setnchannels(1); f.setsampwidth(2); f.setframerate(rate); f.writeframes(values.tobytes())
        media.append(dict(id=name,label='原版提示音' if name=='original' else '修改后提示音',duration=len(values)/rate,sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
    def clip(label,media,start,end):return dict(label=label,media=media,start=start,end=end)
    def side(text,location,clips,order=None):
        result=dict(text=text,location=location,clips=clips)
        if order:result['order']=order
        return result
    data=dict(episode='播客剪辑审核 · 功能演示',version='演示版 2',source_version='演示原版',demo=True,media=media,expected_change_ids=['P01','M01','D01'],items=[
      dict(id='P01',type='pause',title='缩短空档，保留半秒过渡',execution='rendered',reason='这段演示把两秒空档缩至半秒，展示按比例缩短的前后对照。',risk='真实节目需结合呼吸、语气和接话判断；演示秒数不作为默认标准。',before=side('片段 A 结束 → 2 秒空档 → 片段 B 开始','原版 00:02—00:04',[clip('听原空档及上下文','original',1,5)]),after=side('片段 A 结束 → 0.5 秒过渡 → 片段 C 开始（另见 M01 调序）','修改后 00:02—00:02.5',[clip('听修改后衔接','edited',1,3.5)])),
      dict(id='M01',type='move',title='将片段 C 提前到片段 B 之前',execution='rendered',reason='用片段顺序演示调序审核：同时检查原位置抽走后的接法，以及新位置的进入和离开。',risk='请判断是否接受这次顺序调整；真实节目还需核对指代、时间关系和因果关系。',before=side('片段 C 原本位于 B 与 D 之间。这里用不同频率提示音代替真实内容。','原版 C：00:06—00:08',[clip('听原顺序及上下文','original',4,10)],['A','空档','B','C','D']),after=side('片段 C 移到 B 前；C 内容不删，原空档缩短另见 P01。','修改后 C：00:02.5—00:04.5',[clip('听新顺序及上下文','edited',1,8)],['A','短气口','C','B','D']),junctions=[clip('听新位置进入','edited',1.5,3.5),clip('听新位置离开','edited',3.5,5.5),clip('听原位置抽走后','edited',5.5,7.5)]),
      dict(id='D01',type='cut',title='删除片段 D 中的一秒示例声音',execution='rendered',reason='演示如何逐项查看删除范围与真实剪后接缝，不代表这一秒在真实节目中应该删。',risk='选择保留这次删除、恢复原样，或在备注中说明部分恢复范围。',before=side('片段 D 的示例声音中，00:10—00:11 被列为删除范围。','原版 00:10—00:11',[clip('听被删声音及上下文','original',9,12)]),after=side('删除后前后直接相接；修改后接点为 00:08.5。','修改后接点 00:08.5',[clip('听实际剪后接缝','edited',7.5,9.5)]))
    ])
    if language == 'en':
        catalog = json.loads((Path(__file__).resolve().parents[1] / 'assets' / 'review-demo.en.json').read_text(encoding='utf-8'))
        def translate(value):
            if isinstance(value, str):
                return catalog.get(value, value)
            if isinstance(value, list):
                return [translate(v) for v in value]
            if isinstance(value, dict):
                return {k: translate(v) for k, v in value.items()}
            return value
        data = translate(data)
    (folder/'manifest.json').write_text(json.dumps(data,ensure_ascii=False,indent=2), encoding='utf-8')
    (folder/'review.html').write_text(build(data, language=language), encoding='utf-8')
    return data

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('output',type=Path)
    parser.add_argument('--language', choices=['zh-CN', 'en'], default='zh-CN')
    args=parser.parse_args()
    try:create(args.output, language=args.language)
    except (OSError,ValueError) as error:parser.exit(1,str(error)+'\n')
