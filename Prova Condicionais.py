Htrabalhadas = float(input("Digite a quantidade de horas trabalhadas na semana: "))
Hextras = 0
if Htrabalhadas > 44:
  Hnormal = float(input("Digite o valor da hora normal: "))
  Hextras = (Hnormal * 0.5) + Hnormal
  RHtrabalhadas = Htrabalhadas - 44
  print(RHtrabalhadas," horas extras a", Hextras,"cada.")
else:
  print("A jornada foi cumprida corretamente!")