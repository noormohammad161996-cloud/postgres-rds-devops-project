# Docker Commands Cheat Sheet

Common Docker commands used for running PostgreSQL and applications.

---

## Check Docker Version

```bash
docker --version
```

---

## Pull PostgreSQL Image

```bash
docker pull postgres
```

---

## Run PostgreSQL Container

```bash
docker run -d \
--name pg-database \
-e POSTGRES_PASSWORD=root \
-p 5433:5432 \
postgres
```

---

## List Running Containers

```bash
docker ps
```

---

## List All Containers

```bash
docker ps -a
```

---

## Stop Container

```bash
docker stop pg-database
```

---

## Start Container

```bash
docker start pg-database
```

---

## Remove Container

```bash
docker rm pg-database
```

Force remove container:

```bash
docker rm -f pg-database
```

---

## Enter Container Terminal

```bash
docker exec -it pg-database bash
```

---

## Enter PostgreSQL Inside Container

```bash
docker exec -it pg-database psql -U postgres
```

---

## View Docker Images

```bash
docker images
```

---

## Remove Docker Image

```bash
docker rmi postgres
```

---

## View Container Logs

```bash
docker logs pg-database
```

---

## Clean Unused Containers

```bash
docker system prune
```

---

## Example Full Workflow

```bash
docker pull postgres

docker run -d \
--name pg-database \
-e POSTGRES_PASSWORD=root \
-p 5433:5432 \
postgres

docker ps

docker exec -it pg-database psql -U postgres
```
