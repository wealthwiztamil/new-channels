mkdir -p /home/claude/demo/lab; cd /home/claude/demo/lab
setsid jupyter lab --allow-root --no-browser --port 8899 --ServerApp.token='' --ServerApp.password='' --ServerApp.disable_check_xsrf=True >/tmp/lab.log 2>&1 &
