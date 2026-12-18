"""Check the real split on f75r.6 and the hypothetical omitted initial p."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from three_marks import read

for start in ('pcheykeeor','pchey keeor','chey keeor','keeor',''):
    for tail in ('','olky dar okey qokain','olk ydar okey qokain'):
        words = (start+' '+tail).split()
        if words:
            print(' '.join(words),[v for v in range(17) if read(words,v)[0]])
