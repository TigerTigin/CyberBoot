import time

import pyfiglet

result = pyfiglet.figlet_format("CyberBoot", font="Big")
print(result)


timer = 0
loading = "Loading: [----------]"

while timer < 11:
    
    print(loading)
    loading = loading.replace("-","=",1)
    time.sleep(1)
    timer += 1
time.sleep(1)

result2 = pyfiglet.figlet_format("Complete", font="small")
print(result2)
