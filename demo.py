from legibly.pipeline import restore

result = restore("handwriting.jpg.jpg")
print(result["text"])
