print("================================== SISTEMA DE VENDAS ===================================")

i = 0;
total = 0;

venda = float(input("Digite o valor da venda ou -1 para sair: "));

while ((venda != -1 ) and (venda >= 0.0)):
  
    i += 1; # contador = contador + 1; i++
    total += venda; # total = total + venda;

    venda = float(input("Digite o valor da venda ou -1 para sair: "))

if i > 0:
    media = total / i;
else:
    media = 0;

print("=========================== RELATÓRIO DO SISTEMA DE VENDAS =============================")
print(f"\nQuantidade de vendas: {i}");
print("---------------------------------------");
print(f"\nTotal vendido: R$ {total:.2f}");
print("---------------------------------------");
print(f"\nMédia das vendas: R$ {media:.2f}");
print("---------------------------------------");
print("========================================================================================")

                                                                                                                                                                                                                                                                                                                                                                                                                                                            
