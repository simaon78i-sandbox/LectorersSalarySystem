# This is Lectorers hours managing system


# Tools:

* **Fast Api**
* **Pydantic**
* **MySQL**
* **Docker**

---




## Run The Project With:

```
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



