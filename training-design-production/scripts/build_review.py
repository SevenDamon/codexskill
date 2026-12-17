"""Build a self-contained review file from a project JSON or export sample input."""
import argparse
import base64
import json
import math
import re
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parents[1] / 'assets' / 'review.html'
MARKER = '<script id="source" type="application/json">'
def require(ok, why):
    if not ok:
        raise ValueError(why)

def check_text(obj, names, required=()):
    require(isinstance(obj, dict), '预期对象')
    for k in names:
        require(isinstance(obj.get(k, ''), str), f'{k} 必须是文本')
    for k in required:
        require(obj.get(k, '').strip(), f'请填写 {k}')

def pack(data, folder):
    check_text(data, ('project','title','version','ratio'), ('project','title','version'))
    if 'ratio' in data:
        require(re.fullmatch(r'[1-9]\d*\s*/\s*[1-9]\d*', data['ratio']), '画幅示例 16/9')
    require(isinstance(data.get('pages'), list) and data['pages'], 'pages 至少一页')
    used = set()
    for page in data['pages']:
        check_text(page, ('id','title','revision','stage','goal','time','speech','transition','backup','action'), ('id','title'))
        ident = page['id']
        require(ident not in used, f'重复编号 {ident}')
        used.add(ident)
        require(page.get('stage','layout') in ('layout','sample'), f'{ident} 样式标记无效')
        require(isinstance(page.get('states'),list) and page['states'], f'{ident} 缺少预览状态')
        for st in page['states']:
            check_text(st, ('label',), ('label',))
            require(isinstance(st.get('blocks'),list) and st['blocks'], f'{ident} 缺少画面内容')
            for block in st['blocks']:
                require(isinstance(block,list) and len(block) in (6,7), f'{ident} 区块格式有误')
                x,y,w,h,kind,value,*alt = block
                require(all(type(a) in (float,int) and math.isfinite(a) for a in block[:4]) and min(x,y)>=0 and min(w,h)>0 and x+w<=100 and y+h<=100, f'{ident} 区块超出画布')
                require(kind in ('title','accent','text','hint','slot','img') and isinstance(value,str) and all(isinstance(s,str) for s in alt),f'{ident} 区块类型或内容无效')
                if kind=='img':
                    require(not Path(value).is_absolute() and not re.match(r'^[a-zA-Z]+:',value), '图片需使用项目内相对路径')
                    path=(folder/value).resolve()
                    require(path.is_relative_to(folder) and path.is_file(),f'{ident} 图片不在项目内或不存在')
                    mime={'.png':'png','.jpg':'jpeg','.jpeg':'jpeg','.webp':'webp','.gif':'gif'}.get(path.suffix.lower())
                    require(mime, '请使用 PNG、JPEG、GIF 或 WebP')
                    block[5]='data:image/'+mime+';base64,'+base64.b64encode(path.read_bytes()).decode('ascii')
    return json.dumps(data, ensure_ascii=False, allow_nan=False).replace('<',r'\u003c')

def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('source',type=Path,nargs='?',help='审阅数据 JSON')
    cli.add_argument('out',type=Path,help='新文件路径')
    cli.add_argument('--sample',action='store_true',help='生成示例 JSON')
    args=cli.parse_args()
    pre,rest=TEMPLATE.read_text(encoding='utf-8-sig').split(MARKER,1)
    demo,post=rest.split('</script>',1)
    try:
        if args.sample:
            require(args.source is None and args.out.suffix.lower()=='.json','--sample 后给一个 JSON 路径')
            result=json.dumps(json.loads(demo),ensure_ascii=False,indent=2)
        else:
            require(args.source and args.out.suffix.lower()=='.html','请给出输入 JSON 和输出 HTML')
            raw=json.loads(args.source.read_text(encoding='utf-8-sig'))
            result=pre+MARKER+pack(raw,args.source.resolve().parent)+'</script>'+post
        with args.out.open('x',encoding='utf8') as f:
            f.write(result)
    except (OSError,ValueError) as ex:
        cli.error(str(ex))
    print(args.out)
if __name__=='__main__':
    main()
