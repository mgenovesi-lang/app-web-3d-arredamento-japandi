# quali negozi rispondono da qui: una pagina per ciascuno
import urllib.request,gzip,re,time
UA='Mozilla/5.0 (compatible; ListinoCasa/1.0)'
for u in '''https://www.deghi.it/divano-bianco-in-tessuto-teddy-con-gambe-nere-nives
https://www.mondoconv.it/liberty-g381.html
https://www.ikea.com/it/it/p/ivar-mobile-pino-40033763/
https://jysk.it/soggiorno/pouf/pouf-dalager-o56-cm-tessuto-beige
https://www.songmics.it/products/vasagle-tavolino-con-scomparto-aperto-let54.js
https://www.beliani.it/divani/
https://www.miliboo.it/tavolino-industriale-legno-factory-21582.html
https://www.conforama.it/cucine
https://www.benuta.it/tappeto-beige.html
https://www.lampade.it/c/mobili-e-arredamento
https://www.sklum.com/it/
https://www.bonprix.it/sitemaps/category.xml
https://www.westwing.it/sitemap-categories.xml
https://www.obi-italia.it/sitemaps/obi_it_it/sitemap_obi-category.xml'''.split():
    t=time.time()
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA,'Accept-Language':'it-IT,it;q=0.9','Accept':'text/html,application/xml,*/*'}),timeout=25); b=r.read(); b=gzip.decompress(b) if b[:2]==b'\x1f\x8b' else b; s=r.status
    except urllib.error.HTTPError as e: s,b=e.code,b''
    except Exception as e: s,b=str(e)[:60],b''
    print(s,len(b),'InStock' if b'InStock' in b else '-','%.1fs'%(time.time()-t),u)
