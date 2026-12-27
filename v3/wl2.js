const Z=['arun','talk',1600],P2=['priya','talk',1600];
book({
a1:{h:'How much interest *in one month?*',ppl:[['ravi','think',1600]],w:['quiz',{q:'$1,000 at 24% a year. Interest in one month?',opts:[['Ten','$10'],['twenty dollars','$20'],['fifty','$50']],ans:1}]},
a2:{h:'Answer: *$20*',ppl:[Z],w:['calc',{items:[['Twenty four','24% ÷ 12 = 2% a month'],['two percent of','2% × $1,000'],['is twenty.','= $20',UP]]}]},
a3:{h:'Pay $20? *The debt does not move*',ppl:[['ravi','panic',1600]],w:['bars',{max:1250,items:[[0,'Today',1000,BL,'$1,000'],['not move','After paying $20',1000,DN,'$1,000']]}]},
b1:{h:'Change *one thing*',ppl:[Z],w:['big',{s:'$143 fixed',sub:'Never let it drop',i:'1f512',k:'hundred',c:UP,snd:'ding'}]},
b2:{h:'Done in *under 5 years*',ppl:[['ravi','cheer',1600]],w:['bars',{max:24,items:[[0,'Minimum only',16.5,DN,'16½ years'],['under five','$143 fixed',4.75,UP,'4¾ years']],tag:['forty six','You keep $4,600+',UP]}]},
c1:{h:'*Follow and subscribe*',ppl:[['arun','wave',1600],['bull','cheer',300,0,.85]],at:[540,240,800,580],w:['list',{items:[['educational','Not financial advice','1f393'],['subscribe','Follow and subscribe','1f514'],['next','See you next time!','1f44b']]}]}},{a:{bg:'lab',ac:'#7c3aa8',name:''},b:{bg:'class',ac:'#0f9d58',name:''},c:{bg:'wall',ac:'#2f6fd6',name:''}},{tall:1,keys:{a2:[['Twenty four','24÷12='],['one thousand is','C1000×.02=']]}});