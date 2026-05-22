@echo off
REM Cria uma tarefa agendada chamada InstaAutoTask que executa run_insta.bat a cada 15 minutos
schtasks /Create /SC MINUTE /MO 15 /TN "InstaAutoTask" /TR "C:\repositorio\insta\run_insta.bat" /F
echo Tarefa agendada criada: InstaAutoTask
