from is_tsp.tsp import BaseTSPOpt
from is_tsp.test import random_tsp
from copy import deepcopy as copy
import numpy as np
from is_tsp.test import *

"""
TSP-Optimierung (Hill Climb und Schwellenwertakzeptanz)

Aufgabe:
Betrachtet die in der Vorlesung vorgestellten lokale Suchverfahren: Hill Climb (Zufallsaufstieg) und Schwellenwertakzeptanz
Implementiert die beiden Verfahren um für den gegebenen Graphen, der sich aus der Distanzmatrix zusammensetz, 
die kürzeste Rundreise zu finden
"""

simple_distances = np.array([
    [0, 5, 8, 11, 3, 7],
    [5, 0, 10, 4, 9, 12],
    [8, 10, 0, 6, 17, 8],
    [11, 4, 6, 0, 6, 5],
    [3, 9, 17, 6, 0, 11],
    [7, 12, 8, 5, 11, 0]
])

"""
Visualisierung

Im folgenden schauen wir uns das TSP als Graph an.
"""

simple_example = BaseTSPOpt(simple_distances)
simple_example.render()

random_distances = random_tsp(10)
print(random_distances)

random_example = BaseTSPOpt(random_distances)
random_example.render()

"""
 Basisklasse

In der folgenden Klasse müssen die gemeinsamen Funktionen der beiden Optimierungsverfahren implementiert werden. 
Die meisten diseser Funktionen nutzen hierzu einen `numpy` 
[Zufallszahlengenerator](https://numpy.org/doc/stable/reference/random/generator.html) in der Variablen `rng`. Diese sind:

 generate_initial_solution(rng): Initialisierung von neuen Lösungskandidaten
 generate_close_solution(x, rng): Lösung in der Nähe der gegebenen Lösung `x` generieren
 evaluate(x): Lösung evaluieren (Fitness generieren)
"""

class ExtTSPOpt(BaseTSPOpt):
    def __init__(self, distances):
        super().__init__(distances)
                         
    def generate_initial_solution(self, rng):
        
        """
        TODO: implement
        """
        
        return np.zeros(len(self.distances), dtype=np.intp)
                         
    def generate_close_solution(self, x, rng):
        
        """
        TODO: implement
        """
        
        return x
                         
    def evaluate(self, x):
        
        """
        TODO: implement
        """
        
        return 0
    
"""
Zufallsaufstieg (Hill Climbing)

Die folgende Klasse implementiert den Zufallsaufstieg als Erweiterung der Basisklasse `ExtTSPOpt`. Hierfür muss die 
compare_solution Funktion implementiert werden.

compare_solution(f_x, f_temp): Vergleich zweier Fitnesswerte. Gibt `True` zurück wenn `f_temp` besser als `f_x` ist.
"""

class HillClimbTSPOpt(ExtTSPOpt):
    def __init__(self, distances):
        super().__init__(distances)
        
    def compare_solutions(self, f_x, f_temp):
        """
        TODO: implement
        """
        return True
    
    def __str__(self):
        return "Hill Climb Opt"+super().__str__()
    
simple_random = HillClimbTSPOpt(simple_distances)
print(simple_random)


"""
Schwellwertakzeptanz (Threshold Acceptance)

Die folgende Klasse implementiert die Schwellwertakzeptanz als Erweiterung der Basisklasse `ExtTSPOpt`.
 Hierfür müssen der Konstruktor und die `compare_solution` Funktion implementiert werden.

 Konstruktor: Definieren der Anfangsschwelle `threshold` und des Reduktionsparameters `alpha`
 `compare_solution(f_x, f_temp)`: Vergleich zweier Fitnesswerte. Gibt `True` zurück wenn `f_temp` besser als `f_x` ist.
"""
class ThresholdAcceptTSPOpt(ExtTSPOpt):
    def __init__(self, distances, alpha, seed=None):
        super().__init__(distances)
        
        """
        TODO: implement
        """
        
        self.threshold = 0
        self.alpha = 0
        
    def compare_solutions(self, f_x, f_temp):
        
        """
        TODO: implement
        """
        
        return True
    
    def __str__(self):
        return f"Treshold Opt({self.threshold:.2f}, {self.alpha:.2e})"+super().__str__()
    
simple_thresh = ThresholdAcceptTSPOpt(simple_distances, 0.8)
print(simple_thresh)

simple_hc = HillClimbTSPOpt(simple_distances)
random_hc = HillClimbTSPOpt(random_tsp(10))
simple_ta = ThresholdAcceptTSPOpt(simple_distances, 0.8)
random_ta = ThresholdAcceptTSPOpt(random_tsp(10), 0.8)

"""
Testen der Intialisierung
Der Parameter des Tests bestimmt die Anazhl von zufälligen Testinstanzen. Es wird nur HillClimb getestet, 
da die relevanten Funktionen identisch für beide Algorithmen sind.
"""

InitTest(simple_hc, 10)()


#Testen der Generierung naher Lösungen (Der letzte Parameter bestimmt die maximale relative Änderung zwischen Lösungen in Prozent)

CloseTest(simple_hc, 10, 0.5)()

#Testen der Evaluation
EvalTest(simple_hc, 10)()

"""
Testen des Lösungsvergleichs von Schwellwertakzeptanz
die beiden letzen Parameter geben die Anzahl von internen Evaluationen des Optimierers and, die ausgeführt werden, 
sowie die Abweichung nach oben, die von einer zufälligen gewälten Lösung als Vergleichspartner generiert wird.
"""

CompareTATest(simple_ta, 10, 100, 30)()

"""
Testen der Optimierung
hier kann nur der einfache Fall getestet werden, da die korrekte Lösung bekannt sein muss.
"""
OptTest(simple_hc, 37, 100)()

tests = [
    InitTest(simple_hc, 10, i=0),
    InitTest(random_hc, 10, i=1),
    CloseTest(simple_hc, 10, 0.5, i=2),
    CloseTest(random_hc, 10, 0.5, i=3),
    EvalTest(simple_hc, 10, i=4),
    EvalTest(random_hc, 10, i=5),
    CompareTATest(simple_ta, 10, 100, 20, i=6),
    CompareTATest(random_ta, 10, 100, 40, i=7),
    OptTest(simple_hc, 37, 100, i=8),
    OptTest(simple_ta, 37, 20, i=9),
]

[test() for test in tests]
