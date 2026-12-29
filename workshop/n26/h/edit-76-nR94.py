f='/tmp/claude-0/s/419743353919/scratchpad/n26/wt/flight.html'; s=open(f,encoding='utf8').read()
a="if (cam === 'helmet') setMyVehicle(ME); // the driver gets the head back\n"; assert s.count(a)==1; s=s.replace(a,"if (HELM?.on) helmDraw(false); if (cam === 'helmet') setMyVehicle(ME); // the driver gets the head back\n"); open(f,'w',encoding='utf8').write(s)
