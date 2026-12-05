# Notebook — Short Questions and Answers
## Docker User Management System

### 1. What is Docker?
Docker is a platform that packages an application and everything it needs
(libraries, dependencies, settings) into a lightweight, portable unit
called a container, so the application runs the same way on any machine.

### 2. What is the difference between a Docker image and a container?
An image is a read-only template or blueprint that contains the application
code and its dependencies. A container is a running instance created from
an image. One image can create many containers, and a container can be
started, stopped, and deleted without changing the image.

### 3. What is Docker Compose?
Docker Compose is a tool for running multi-container applications.
You describe all services, networks, and volumes in one
`docker-compose.yml` file and start them together with a single command,
`docker compose up`.

### 4. Why is WSL 2 used with Docker Desktop on Windows?
Docker needs a Linux kernel to run Linux containers. WSL 2 (Windows
Subsystem for Linux, version 2) provides a real Linux kernel inside
Windows, so Docker Desktop can run Linux containers efficiently on
a Windows laptop.

### 5. What is a Docker volume and why does PostgreSQL need one?
A volume is storage outside a container that survives when the container
is stopped or deleted. PostgreSQL needs one because its data lives in
the database files; without a volume, deleting the container would
delete all user data. In this project the volume is `postgres_data`.

### 6. What is PostgreSQL?
PostgreSQL is a free, open-source relational database management system.
It stores data in tables with rows and columns, supports SQL, and is
known for reliability, data integrity, and support for advanced features.

### 7. What is the purpose of docker-compose.yml?
It is the configuration file for Docker Compose. It defines the services
(here `db` and `app`), their images, ports, environment variables,
volumes, networks, health checks, and dependencies between services.

### 8. What is the difference between docker compose up and docker compose down?
`docker compose up` creates and starts the containers, networks, and
volumes defined in the file. `docker compose down` stops and removes
the containers and networks. Data in a named volume is kept unless
you add `-v`, which deletes the volumes too.

### 9. How does Python connect to PostgreSQL?
Python connects through a database driver and a library such as
SQLAlchemy. The application uses a connection string (DATABASE_URL),
for example `postgresql+psycopg://admin:password@db:5432/UserDetails`,
where `psycopg` is the PostgreSQL driver and `db` is the database
service name on the Docker network.

### 10. What are CRUD operations?
CRUD stands for Create, Read, Update, Delete — the four basic operations
on stored data. In this API: POST creates a user, GET reads users,
PUT updates a user, and DELETE removes a user.

### 11. What is a primary key?
A primary key is a column (or combination of columns) that uniquely
identifies each row in a table. It cannot be empty and cannot repeat.
In the `users` table, `id` is the primary key.

### 12. Why use parameterized SQL queries?
Parameterized queries pass user input as parameters instead of joining
it into the SQL text. This prevents SQL injection attacks, where an
attacker could inject malicious SQL, and it also handles special
characters and data types safely. SQLAlchemy does this automatically.

### 13. What is requirements.txt?
It is a text file that lists all the Python packages an application
needs, with their versions where required. Running
`pip install -r requirements.txt` installs all of them at once,
so the project works the same on every machine.

### 14. What happens to volume data when a container is restarted?
Nothing is lost. Data in a named volume is stored outside the container,
so restarting, stopping, or recreating the container keeps the data.
Only `docker compose down -v` (or deleting the volume) removes it.

### 15. What is the difference between git and GitHub?
Git is a version-control tool installed on your computer; it tracks
changes in files, commits, and branches locally. GitHub is a website
that hosts Git repositories online, so you can store, share, and
collaborate on code, and run automation such as GitHub Actions.

### 16. What do git init, git add, git commit and git push do?
- `git init` — creates a new empty Git repository in a folder.
- `git add` — stages (selects) changed files for the next commit.
- `git commit` — saves the staged changes as a snapshot with a message.
- `git push` — uploads the committed changes from your computer to
  a remote repository such as GitHub.
