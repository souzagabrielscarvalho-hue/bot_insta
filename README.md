# Insta Automation

Scripts para automatizar comentários no Instagram (desenvolvimento local).

Arquivos principais:
- `insta.py` - script Python que faz login e envia comentários.
- `run_insta.bat` - wrapper para executar o script usando o Python do ambiente virtual.
- `install_task.bat` - cria uma tarefa agendada Windows (`InstaAutoTask`) que executa `run_insta.bat` a cada 15 minutos.
- `uninstall_task.bat` - remove a tarefa agendada.

Instalação / Uso rápido:
1. Ative o ambiente virtual e garanta dependências instaladas:

```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Teste localmente:

```powershell
.\.venv\Scripts\python.exe .\insta.py
```

3. Para criar a tarefa agendada (executar como Administrador no PowerShell):

```powershell
install_task.bat
```

4. Para remover a tarefa agendada:

```powershell
uninstall_task.bat
```

Observação: ajustar caminhos e credenciais de acordo com o ambiente. Use com responsabilidade.
