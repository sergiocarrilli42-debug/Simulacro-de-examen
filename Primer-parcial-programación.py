## 1. Un colegio privado de la ciudad desea saber el porcentaje de niñas y porcentaje de niños, de su escuela primaria en específico de
## grupos de cuarto grado. Desarrolla un algoritmo que realice dicha función

cantidad_niñas=int(input("Ingrese el total de niñas en los salones de cuarto grado: "))
cantidad_niños=int(input("Ingrese el total de niños en los salones de cuarto grado: "))
total_niños=cantidad_niñas+cantidad_niños
porcentaje_niñas=cantidad_niñas*100/total_niños
porcentaje_niños=cantidad_niños*100/total_niños
print(f"El porcentaje de niñas de cuarto grado es de {porcentaje_niñas:.0f} % y de niños es {porcentaje_niños:.0f} %")

## 2. Una empresa necesita un programa que obtenga e imprima la siguiente información del empleado: nombre, número de horas trabajadas,
## salario bruto, salario neto y seguro social obligatorio. Para obtener la información cuenta con los siguientes datos: nombre, sueldo
## por hora, horas trabajadas y factor de exoneración.
## El salario bruto se calcula: salario bruto=sueldo por hora *(1.5*(horas-40)+40)
## El descuento del seguro social es equivalente al 6% del salario bruto, además el empleado se le descuenta n impuesto el cual se calcula:
## Impuesto=(salario bruto-580*factor de exoneración)*20/100
## El sueldo neto se obtiene restándole al salario bruto los descuentos de seguro social y de impuestos.

nombre=str(input("Ingrese su nombre: "))
sueldo_por_hora=float(input("Ingrese su sueldo que gana por hora: "))
horas_trabajadas=int(input("Ingrese sus horas trabajadas: "))
factor_exoneracion=float(input("Ingrese su factor de exoneración: "))
salario_bruto=sueldo_por_hora*(1.5*(horas_trabajadas-40)+40)
descuento_seguro_social=salario_bruto*0.06
impuesto=(salario_bruto-580*factor_exoneracion)*20/100
salario_neto=salario_bruto-descuento_seguro_social-impuesto
print(f"Su nombre es {nombre}, sus horas trabajadas son: {horas_trabajadas} hrs, su salario bruto es de: {salario_bruto:.2f}, su salario neto es de: {salario_neto:.2f} y el seguro social obligatorio es de: {descuento_seguro_social:.2f}")