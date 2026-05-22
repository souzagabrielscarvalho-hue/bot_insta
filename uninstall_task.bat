@echo off
REM Remove a tarefa agendada InstaAutoTask
schtasks /Delete /TN "InstaAutoTask" /F
echo Tarefa agendada removida: InstaAutoTask
