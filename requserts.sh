curl -X POST "http://127.0.0.1:8000/article/search"  -H "Content-Type: application/json" -d '{"text": "Дуб"}'


curl -X POST "http://127.0.0.1:8000/article/" -H "Content-Type: application/json" -d '{"title": "Лукоморье", "content": "У Лукоморья дуб зеленый, Златая цепь на дубе том"}'


curl -X POST "http://127.0.0.1:6333/collections/articles/points/scroll" -H "Content-Type: application/json" -d '{"limit": 5}'

curl 127.0.0.1:8000/article/