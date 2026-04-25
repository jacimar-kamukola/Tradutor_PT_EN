from deep_translator import GoogleTranslator


def trad(texto,lin_0,lin_1):

    if(lin_0 == "Ingles" and lin_1 == "Portugues"):
        traducao = GoogleTranslator(source="en", target="pt").translate(texto)
        return traducao
    
    elif(lin_0 == "Portugues" and lin_1 == "Ingles"):
        traducao = GoogleTranslator(source="pt", target="en").translate(texto)
        return traducao
    
    elif(lin_0 == "Ingles" and lin_1 == "Ingles"):
        traducao = GoogleTranslator(source="en", target="en").translate(texto)
        return traducao
    
    elif(lin_0 == "Portugues" and lin_1 == "Portugues"):
        traducao = GoogleTranslator(source="pt", target="pt").translate(texto)
        return traducao
       
    else:
        traducao = "Erro, tente senlicionar os idiomas.\nError, try selecting the languages"
        return traducao
        


    

    return traducao