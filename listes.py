1  documents = ["rh.txt", "procedure.pdf", "formation.docx"]
 2  
 3  print(documents[0])
 4  print(documents[-1])
 5  print(len(documents))
 6  
 7  documents.append("contrat.txt")
 8  print(documents)
 9  
10  for doc in documents:
11      print("Lecture du fichier :", doc)
