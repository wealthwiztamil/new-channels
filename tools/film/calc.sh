pkill -f soffice; pkill Xvfb; sleep 1
Xvfb :7 -screen 0 1920x1080x24 >/dev/null 2>&1 & export DISPLAY=:7; sleep 1; openbox >/dev/null 2>&1 &
P=/tmp/lo; mkdir -p $P/user
cat > $P/user/registrymodifications.xcu <<'X'
<?xml version="1.0" encoding="UTF-8"?><oor:items xmlns:oor="http://openoffice.org/2001/registry" xmlns:xs="http://www.w3.org/2001/XMLSchema" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
<item oor:path="/org.openoffice.Office.UI.ToolbarMode/Applications/org.openoffice.Office.UI.ToolbarMode:Application['Calc']"><prop oor:name="Active" oor:op="fuse"><value>notebookbar.ui</value></prop></item>
<item oor:path="/org.openoffice.Office.Common/Misc"><prop oor:name="ShowTipOfTheDay" oor:op="fuse"><value>false</value></prop><prop oor:name="FirstRun" oor:op="fuse"><value>false</value></prop><prop oor:name="PerformFileExtCheck" oor:op="fuse"><value>false</value></prop></item>
<item oor:path="/org.openoffice.Setup/Product"><prop oor:name="ooSetupLastVersion" oor:op="fuse"><value>24.2</value></prop></item>
<item oor:path="/org.openoffice.Setup/Office"><prop oor:name="ooSetupInstCompleted" oor:op="fuse"><value>true</value></prop></item>
</oor:items>
X
SAL_FORCEDPI=130 setsid soffice -env:UserInstallation=file://$P --norestore --nologo --calc "--accept=socket,host=localhost,port=2002;urp;" /home/claude/demo/kadai.xlsx >/tmp/lo.log 2>&1 &
sleep 14; xdotool search --onlyvisible --name kadai | head; W=$(xdotool search --onlyvisible --name kadai | tail -1); xdotool windowactivate $W; xdotool windowsize $W 1920 1080; xdotool windowmove $W 0 0; sleep 2
ffmpeg -v error -y -f x11grab -video_size 1920x1080 -i :7 -frames:v 1 /tmp/lo.png
