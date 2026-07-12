Feature: Validación del formulario "Contact Us"
  Como usuario
  Quiero enviar el formulario de contacto
  Para comunicar mis datos y comentarios

  Background:
    Given el usuario está en el formulario "Contact Us"

  Scenario: Enviar el formulario con todos los campos vacíos
    When el usuario hace clic en "SEND"
    Then el sistema debe mostrar un error en First Name
    And el sistema debe mostrar un error en Last Name
    And el sistema debe mostrar un error en Email Address
    And el sistema debe mostrar un error en Comments
    And el sistema debe mostrar un mensaje indicando que debe aceptar los términos y condiciones

  Scenario: Enviar el formulario con un email inválido
    When el usuario introduce "María" en First Name
    And el usuario introduce "López" en Last Name
    And el usuario introduce "maria@test" en Email Address
    And el usuario introduce "Hola" en Comments
    And el usuario acepta los términos y condiciones
    And el usuario hace clic en "SEND"
    Then el sistema debe mostrar un mensaje indicando que el email no tiene un formato válido

  Scenario: Enviar el formulario sin aceptar los términos y condiciones
    When el usuario introduce "Juan" en First Name
    And el usuario introduce "Pérez" en Last Name
    And el usuario introduce "juan@mail.com" en Email Address
    And el usuario introduce "Hola" en Comments
    And el usuario no acepta los términos y condiciones
    And el usuario hace clic en "SEND"
    Then el sistema debe mostrar un mensaje indicando que es obligatorio aceptar los términos y condiciones

  Scenario: Enviar el formulario con datos válidos
    When el usuario introduce "Ana" en First Name
    And el usuario introduce "Ruiz" en Last Name
    And el usuario introduce "ana@mail.com" en Email Address
    And el usuario introduce "Consulta" en Comments
    And el usuario acepta los términos y condiciones
    And el usuario hace clic en "SEND"
    Then el sistema debe enviar el formulario correctamente

  Scenario: Enviar el formulario con números en First Name y Last Name
    When el usuario introduce "3232" en First Name
    And el usuario introduce "232323232" en Last Name
    And el usuario introduce "test@mail.com" en Email Address
    And el usuario introduce "Hola" en Comments
    And el usuario acepta los términos y condiciones
    And el usuario hace clic en "SEND"
    Then el sistema debe mostrar un mensaje indicando que el formato del nombre y apellidos no es válido
