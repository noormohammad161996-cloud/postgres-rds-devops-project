# PostgreSQL + Python + Docker Practice Project

## Overview

This project demonstrates how to connect a Python application to a PostgreSQL database running inside a Docker container.
It includes basic database operations such as creating tables, inserting data, and retrieving records.

This exercise is useful for learning backend development and DevOps workflows.

---

## Technologies Used

* Python
* PostgreSQL
* Docker
* psycopg2 (PostgreSQL driver for Python)
* Virtual Environment (venv)

---

## Project Structure

```
postgres-project
│
├── app.py              # Python script to connect to PostgreSQL
├── requirements.txt    # Python dependencies
├── notes.text          # Personal notes
└── README.md           # Project documentation
```

---

## Step 1: Create Python Virtual Environment

Navigate to the project directory and create a virtual environment.

```
python3 -m venv venv
```

Activate the virtual environment.

```
source venv/bin/activate
```

---

## Step 2: Install Required Python Package

Install the PostgreSQL driver.

```
pip install psycopg2-binary
```

You can also add the dependency to `requirements.txt`:

```
psycopg2-binary
```

---

## Step 3: Pull PostgreSQL Docker Image

Download the official PostgreSQL image.

```
docker pull postgres
```

---

## Step 4: Run PostgreSQL Container

Run the PostgreSQL container using Docker.

```
docker run -d \
--name pg-database \
-e POSTGRES_PASSWORD=root \
-p 5433:5432 \
postgres
```

Explanation:

* `--name pg-database` : container name
* `POSTGRES_PASSWORD=root` : sets database password
* `5433:5432` : maps local port to container port

---

## Step 5: Verify Container Is Running

```
docker ps
```

Example output:

```
CONTAINER ID   IMAGE      PORTS
xxxxxxx        postgres   0.0.0.0:5433->5432/tcp
```

---

## Step 6: Connect to PostgreSQL Container

Open PostgreSQL shell inside the container.

```
docker exec -it pg-database psql -U postgres
```

---

## Step 7: Create Database

Inside PostgreSQL shell:

```
CREATE DATABASE devopsdb;
```

Connect to the database:

```
\c devopsdb
```

---

## Step 8: Create Table

```
CREATE TABLE users (
id SERIAL PRIMARY KEY,
name VARCHAR(255),
email VARCHAR(255),
password VARCHAR(255)
);
```

---

## Step 9: Python Database Connection

Example Python code (`app.py`):

```
import psycopg2

conn = psycopg2.connect(
    database="devopsdb",
    host="localhost",
    user="postgres",
    password="root",
    port="5433"
)

cur = conn.cursor()

cur.execute("SELECT * FROM users")
rows = cur.fetchall()

for row in rows:
    print(row)

conn.close()
```

---

## Step 10: Run the Python Application

Execute the script.

```
python app.py
```

Expected output:

```
Table created successfully
(1, 'John', 'john@email.com', '123456')
```

---

## Docker Management Commands

Stop container

```
docker stop pg-database
```

Start container

```
docker start pg-database
```

Remove container

```
docker rm -f pg-database
```

---

## Architecture

```
Python Application
        │
        ▼
psycopg2 Driver
        │
        ▼
PostgreSQL Database
(Running in Docker Container)
```

---

## Learning Outcome

After completing this project you will understand:

* Running PostgreSQL in Docker
* Creating databases and tables
* Connecting Python to PostgreSQL
* Running SQL queries from Python
* Basic backend data workflow




# PostgreSQL → Docker → AWS RDS DevOps Practice

This project demonstrates connecting a Python application to PostgreSQL locally, inside Docker, and in AWS RDS.

## Technologies Used

- PostgreSQL
- Docker
- Python
- psycopg2
- AWS RDS

## Project Architecture

Local Machine
      │
      ▼
Python Application (psycopg2)
      │
      ▼
PostgreSQL Database
      │
      ▼
Docker Container
      │
      ▼
AWS RDS PostgreSQL


## Steps Covered

### 1 Install PostgreSQL
Install PostgreSQL in Ubuntu.

```bash
sudo apt install postgresql postgresql-contrib

2 Create Database
CREATE DATABASE devopsdb;
3 Create Table
CREATE TABLE users (
id SERIAL PRIMARY KEY,
name VARCHAR(100),
email VARCHAR(100),
password VARCHAR(100)
);

4 Insert Data
INSERT INTO users(name,email,password)
VALUES ('Noor Mohammad','noor@email.com','123456');
5 Run PostgreSQL with Docker
docker run -d \
--name pg-database \
-e POSTGRES_PASSWORD=root \
-p 5433:5432 \
postgres
6 Python Database Connection
import psycopg2
conn = psycopg2.connect(
    host="RDS-ENDPOINT",
    database="devopsdb",
    user="postgres",
    password="PASSWORD",
    port="5432"
)
7 Connect to AWS RDS
psql -h RDS-ENDPOINT -U postgres -d postgres -p 5432
Output
(1, 'Noor Mohammad', 'noor@email.com', '123456')

Author

Noor Mohammad
DevOps Learning Project