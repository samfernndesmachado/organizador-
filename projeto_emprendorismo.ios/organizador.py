import os
import shutil

tipos={'.txt': 'documentos',
       '.pdf': 'documentos',
       '.png': 'imagens',
       '.html': '.html'
       }

pasta_origem=input('digite qual a pasta original: ')
arquivos=os.listdir(pasta_origem)
print('arquivos encontrados',arquivos)

for arquivo in arquivos:
    caminho_completo=os.path.join(pasta_origem,arquivo)

    if os.path.isfile(caminho_completo):
     nome,extensao=os.path.splitext(arquivo)
     extensao=extensao.lower()

     if extensao in tipos:
      pasta_destino=os.path.join(pasta_origem,tipos[extensao])

      if not os.path.exists(pasta_destino):
       os.mkdir(pasta_destino)
       print(f'pasta {tipos[extensao]} criada! ')

      shutil.move(caminho_completo,pasta_destino)
      print(f'movendo {arquivo} para {pasta_destino}')
print('organizaçao concluida')