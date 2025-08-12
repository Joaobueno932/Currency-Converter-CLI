import requests, json, sys, os, time

API = 'https://api.exchangerate.host/latest'

def fetch_rates(base='USD'):
    try:
        r = requests.get(API, params={'base': base}, timeout=5)
        r.raise_for_status()
        data = r.json()
        with open('rates_cache.json','w', encoding='utf-8') as f:
            json.dump(data, f)
        return data
    except Exception as e:
        print('Falha ao buscar online, usando cache local:', e)
        with open('rates_cache.json','r', encoding='utf-8') as f:
            return json.load(f)

def convert(amount, from_cur, to_cur):
    data = fetch_rates(base=from_cur.upper())
    rate = data['rates'].get(to_cur.upper())
    if rate is None:
        raise SystemExit(f"Moeda {to_cur} não encontrada.")
    return amount * rate

if __name__ == '__main__':
    if len(sys.argv) != 4:
        print('Uso: python convert.py <valor> <de> <para>')
        print('Ex.: python convert.py 100 USD BRL')
        sys.exit(1)
    amount = float(sys.argv[1])
    de = sys.argv[2]
    para = sys.argv[3]
    resultado = convert(amount, de, para)
    print(f"{amount} {de} = {resultado:.2f} {para}")
