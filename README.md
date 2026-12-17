# This is Lectorers hours managing system

### In this project i made 5 endpoints that 4 of them making basic crud for the lecturers
### I the fifth endpoint there is a logical salary calculation for every lecturer and in total.


# Tools:

* **Fast Api**
* **Pydantic**
* **MySQL**
* **Docker**

---
## Project endpoints:

| Method | Endpoint |
| :---: |:---:|
|POST | /lecturers |
|GET | /lecturers |
|PUT | /lecturers/{id} |
|DELETE | /lecturers/{id} |
|GET | /salary/calculate |

## Create Table commands:
```
create table if not exists lecturers(
        id int primary key auto_increment,
        name varchar(255) not null,
        hourly_rate	DECIMAL(10,2) not null);

create table if not exists lecturer_availability(
        id int primary key auto_increment,
        lecturer_id int not null,
        day varchar(20) not null,
        start_hour int not null,
        end_hour int not null,
        foreign key(lecturer_id) references lecturers(id));
```
## DataBase schema:

### Table lecturers:

| column | type |
| :---: | :---: |
| id | INT AUTO\_INCREMENT |
| name | VARCHAR(255) |
| hourly\_rate | DECIMAL(10,2) |

### Table lecturer_availability:

| column | type |
| :---: | :---: |
| id | INT AUTO\_INCREMENT |
| lecturer\_id | INT |
| day | VARCHAR(20) |
| start\_hour | INT |
| end\_hour | INT |

## Salary calculation explanaition:

```
I made the every calculation by different function and the i fetch all the data and calculate per day
for every lecturer,in the main calculation function: if the lecturer was alredy exsits, i added his/her stats
into thier place else i made new place for them with the first stats.
i used this method in order to calculate overtime and regular hour each per the whol day and not 
by week
```

## Run The Project With:

### I made ps1 script file for windows in order to give you a shortcut for running the project:

**look for file named runscript.ps1 and run**

```
git clone https://github.com/simaon78i-sandbox/LectorersSalarySystem.git

cd LectorersSalarySystem

./runscript.ps1
```
## If you insist the other way run:
```
git clone https://github.com/simaon78i-sandbox/LectorersSalarySystem.git
cd LectorersSalarySystem

#creating virtual enviroment

py -m venv .venv
./.venv/Scripts/activate/ps1

#installing require python libraries

pip install -r requirements.txt

#checking if you have docker on youre computer

winget install Microsoft.Wsl
winget install docker

#start docker desktop & builed mysql container

docker desktop start
docker run -d --name keshev-luz-mysql -e MYSQL_ROOT_PASSWORD=root123 -e MYSQL_DATABASE=keshev_luz -p 3306:3306 mysql:8.4

#not nececery but if you already have the container use this instead of run command
#docker start keshev-luz-mysql 

#runing the server, but little sleep first to let the db run fully

sleep -seconds 5
uvicorn main:app --reload
```

## Author: Shimon Ifrach



