# PostgreSQL Commands Cheat Sheet

Commands for managing PostgreSQL locally or inside Docker.

---

## Start PostgreSQL Service (Linux)

```bash
sudo service postgresql start
```

Check service status:

```bash
sudo systemctl status postgresql
```

---

## Login to PostgreSQL

```bash
sudo -i -u postgres
psql
```

---

## Show Databases

```sql
\l
```

---

## Create Database

```sql
CREATE DATABASE devopsdb;
```

---

## Connect to Database

```sql
\c devopsdb
```

---

## Show Tables

```sql
\dt
```

---

## Create Table

```sql
CREATE TABLE users (
id SERIAL PRIMARY KEY,
name VARCHAR(100),
email VARCHAR(100),
password VARCHAR(100)
);
```

---

## Insert Data

```sql
INSERT INTO users(name,email,password)
VALUES ('Noor Mohammad','noor@email.com','123456');
```

---

## Read Data

```sql
SELECT * FROM users;
```

---

## Describe Table

```sql
\d users
```

---

## Delete Table

```sql
DROP TABLE users;
```

---

## Delete Database

```sql
DROP DATABASE devopsdb;
```

---

## Exit PostgreSQL

```sql
\q
```
