pip freeze > requirements.txt
chmod +x ./entrypoint.sh
http://localhost:8001/
docker-compose up -d --build
./manage.py startapp taskapp
docker exec -it django-message-provider /bin/sh
./manage.py shell 
from celery_worker.tasks import sharedTask
sharedTask.delay()