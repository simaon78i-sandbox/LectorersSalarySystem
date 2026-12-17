write-host "================================="
write-host "Creating virtual enviroment..."
write-host "================================="

py -m venv .venv
./.venv/Scripts/Activate.ps1

write-host "OK✅"

write-host "================================="
write-host "installing dependencies"
write-host "================================="

#installing require python libraries

pip install -r requirements.txt

write-host "OK✅"

write-host "===================================="
write-host "checking if docker installed/updated"
write-host "===================================="

#checking if you have docker on youre computer

winget install Microsoft.Wsl
winget install docker

write-host "OK✅"

write-host "==================================================="
write-host "starting docker desktop & starting mysql container"
write-host "===================================================="

#start docker desktop & builed mysql container

docker desktop start
docker run -d --name keshev-luz-mysql -e MYSQL_ROOT_PASSWORD=root123 -e MYSQL_DATABASE=keshev_luz -p 3306:3306 mysql:8.4
#not nececery but if you already have the container use this instead of run command
docker start keshev-luz-mysql 
write-host "OK✅"


write-host "==================================================="
write-host "sleeping for 5 seconds"
write-host "running the server.."
write-host "open UI Swagger in: http://127.0.0.1:8000/docs"
write-host "===================================================="

#runing the server, but little sleep first to let the db run fully

sleep -seconds 5
uvicorn main:app --reload

write-host "OK✅"
