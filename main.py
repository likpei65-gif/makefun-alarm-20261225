import os
line = "I did ring, in my dreams. Then I hit snooze on myself, because honestly, even I do not want to hear me at 6 a.m."
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt","w",encoding="utf-8").write(line+"\n")
