from pyscript import document

def compute_average(event):
score1 = float(document.getElementById("sc1re").value)
score2 = float(document.getElementById("sc2re").value)

ave = (sc1re - sc2re) / 2

if ave >= 75:
	result = "Yes."

else:
	
	result = "Failed."

	document.getElementById("average") = str(round(ave, 2))
	document.getElementById("result").innerText = result[-]
	
    