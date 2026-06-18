.PHONY: admin start stop build-gateway build-api build-all

admin:
	DJANGO_SUPERUSER_PASSWORD=123123 \
	DJANGO_SUPERUSER_EMAIL=admin@test.test \
	uv run manage.py createsuperuser --name="Super User" --noinput || true

start:
	docker compose -f docker-compose.dev.yaml up -d --build

stop:
	docker compose -f docker-compose.dev.yaml down

build-gateway:
	docker buildx build --platform linux/amd64 --progress=plain --pull \
	  --file=docker/nginx/Dockerfile --tag=exlh/swarm-gateway:0.1 docker/nginx
	docker push exlh/swarm-gateway:0.1                                                                                               

build-api:
	docker buildx build --platform linux/amd64 --progress=plain --pull \
	  --file=docker/api/Dockerfile --tag=exlh/swarm-django:0.1 .
	docker push exlh/swarm-django:0.1                                                                                                

build-all: build-gateway build-api

