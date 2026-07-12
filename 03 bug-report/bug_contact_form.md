# Bug Report – Validación incorrecta en el formulario "Contact Us"

## 🐞 Título
Mensajes de validación incorrectos al introducir números en los campos First Name y Last Name.

## 🟦 Severidad
Alta

## 🟦 Prioridad
Alta

## 🟦 Entorno
Aplicación web – Formulario "Contact Us"

## 🟦 Descripción
Al introducir valores numéricos en los campos de nombre y apellidos, el sistema muestra mensajes de error que no corresponden con los campos existentes.  
Además, aparece un mensaje referente a un campo inexistente (“full name”), lo cual genera confusión y no refleja la validación real del formulario.

El documento original muestra los mensajes:
> "The first name field is required",  
> "The last name field is required",  
> "The full name field is required".

## 🟦 Pasos para reproducir
1. Given el usuario está en el formulario "Contact Us"
2. When el usuario introduce "3232" en First Name
3. And el usuario introduce "232323232" en Last Name
4. Then el sistema muestra un mensaje indicando que "The first name field is required"


## 🟦 Resultado actual 
- Se muestran mensajes de error que no corresponden con la validación real.  
- Se muestra un mensaje referente a un campo inexistente (“The full name field is required”).  
- No se indica que el formato de nombre/apellidos es inválido.

## 🟦 Resultado esperado  
- Los mensajes deben corresponder a los campos existentes.  
- No debe mostrarse ningún mensaje sobre un campo inexistente.  
- Debe mostrarse un mensaje indicando que el formato de nombre y apellidos no es válido.

---

