1️⃣ Always Check Your Current Path First

Before running any command, check where you are.

Run:

pwd

Example output:

/mnt/g/postgres-project

This tells you your current working directory.

2️⃣ Understand the Terminal Prompt
Your terminal shows the path automatically.

Example:

(venv) noor@LAPTOP-ELA3HV5K:/mnt/g/postgres-project$

Breakdown:

Part	Meaning
(venv)	virtual environment active
noor	username
LAPTOP-ELA3HV5K	computer name
/mnt/g/postgres-project	current folder
So any command you run will work inside this folder.

3️⃣ Commands That Must Run in Project Folder

These commands must run where your project files exist.

Correct path:

/mnt/g/postgres-project

Commands:

ls
python app.py
pip install psycopg2-binary
source venv/bin/activate
Why?
Because app.py is inside this folder.

4️⃣ Commands That Can Run Anywhere

Some commands do not depend on folder location.

Examples:

docker ps
docker pull postgres
docker run ...
sudo service postgresql start

These are system commands.
5️⃣ Commands That Must Run Inside PostgreSQL

When you see this prompt:

postgres=#

or

devopsdb=#

You are inside PostgreSQL shell (psql).

Only SQL commands work here:

CREATE DATABASE devopsdb;
\c devopsdb
SELECT * FROM users;
You cannot run:

python app.py
docker ps

because those are Linux commands.
6️⃣ Visual Map of Where Commands Run

This diagram helps a lot.

Linux Terminal
(noor@LAPTOP-ELA3HV5K)

│
├── Docker commands
│     docker ps
│     docker run
│
├── Project folder
│     /mnt/g/postgres-project
│        python app.py
│        pip install
│
└── PostgreSQL shell
      postgres=#
      CREATE DATABASE
      SELECT * FROM users

7️⃣ One Habit That Will Fix This Problem

Before any command ask yourself:

Question 1

Am I inside PostgreSQL?

If prompt ends with:

=#

then SQL commands only.

Question 2

Am I inside my project folder?

Check with:
pwd

If not, move there:

cd /mnt/g/postgres-project
8️⃣ Most Useful Navigation Commands

Go to project:

cd /mnt/g/postgres-project

Go back one folder:
cd ..

Go home directory:

cd ~

See files:

ls

See current path:

pwd
9️⃣ DevOps Trick Professionals Use

Before running an application they always run:

pwd
ls

This confirms:

correct directory

files exist

command will work

🔟 Example of Correct Workflow

Start project:

cd /mnt/g/postgres-project
pwd
ls
source venv/bin/activate
python app.py




# Terminal Path Guide (Linux / WSL)

This guide helps avoid confusion about **which directory you are in and where to run commands**.

---

## Check Current Directory

```bash
pwd
```

Example output

```
/mnt/g/postgres-project
```

---

## List Files in Current Folder

```bash
ls
```

Detailed view:

```bash
ls -l
```

---

## Navigate Between Directories

Go to project folder:

```bash
cd /mnt/g/postgres-project
```

Go to home directory:

```bash
cd ~
```

Go back one folder:

```bash
cd ..
```

Go to root directory:

```bash
cd /
```

---

## Create New Folder

```bash
mkdir docs
```

Create nested folders:

```bash
mkdir -p tutorials/devops-notes
```

---

## Create Files

```bash
touch README.md
```

```bash
touch app.py
```

---

## Open Project in VS Code

```bash
code .
```

---

## Useful Checks Before Running Code

Always run these two commands before executing scripts:

```bash
pwd
ls
```

---

## Example Workflow

```bash
cd /mnt/g/postgres-project
pwd
ls
source venv/bin/activate
python app.py
```

---

## Terminal vs PostgreSQL vs Docker

```
Linux Terminal
(noor@machine)

├── Docker commands
│      docker ps
│      docker run
│
├── Project folder
│      python app.py
│      pip install
│
└── PostgreSQL shell
       CREATE DATABASE
       SELECT * FROM users
```
