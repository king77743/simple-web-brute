import requests

def scan(url):
    direction=["robots.txt","admin","backup"]
    head = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; rv:155.0) Gecko/20100101 Firefox/155.0"
        }
    
    bad_code=[404,403,410,429,405]
    bad_url=f"https://{url}/404_CHECK_PATH"
    
    try:
        bad_req=requests.get(bad_url,timeout=2,headers=head)
        bad_len=(len(bad_req.content))
    except Exception as e:
        print(f"Ошибка при подключение к {url}: {e}")
        return

    
    for cat in direction:
        r=f"https://{url}/{cat}"
        try:
            good_req=requests.get(r,timeout=2,headers=head)
            
        
            if len(good_req.content)>bad_len and good_req.status_code not in bad_code:
                print(f"Найдена директория: {cat}")
            elif len(good_req.content)<bad_len:
                print(f'Найдена директория: {cat} , статус кода: {good_req.status_code}')
        except requests.RequestException:
            print(f"Ошибка к директории: {cat}")
            continue
try:
    ur=input("Домен: ")
    if ur:
        scan(ur) 
except KeyboardInterrupt:
    print(f"\nОстановлено")
