% Puente de practica: recibe argumentos de la interfaz, llama al nucleo
% existente y devuelve resultados JSON. No ejecuta codigo recibido de la IA.
:- consult(cargar).
:- use_module(library(http/json)).
:- initialization(main, main).

main :-
    set_stream(current_output, encoding(utf8)),
    current_prolog_flag(argv, Args),
    catch(
        ( ejecutar(Args, Resultado)
        -> Respuesta = Resultado
        ; Respuesta = _{ok:false, error:"La consulta no pudo ejecutarse."}
        ),
        Error,
        ( message_to_string(Error, Texto),
          Respuesta = _{ok:false, error:Texto}
        )
    ),
    json_write_dict(current_output, Respuesta),
    nl.

ejecutar([analizar, D, RondaTexto, Archivo], Respuesta) :-
    atom_number(RondaTexto, Ronda),
    integer(Ronda),
    between(0, 3, Ronda),
    reemplazar(D, Ronda, Archivo),
    estado(D, Respuesta).
ejecutar([estado, D], Respuesta) :-
    estado(D, Respuesta).

estado(D, Respuesta) :-
    findall(H, desc(D, H), Hechos0),
    sort(Hechos0, Hechos),
    findall(Texto,
            (member(H, Hechos),
             format(string(Texto), '~q.', [hecho(D,H)])),
            HechosTexto),
    contradicciones(D, Cs),
    explicar_todas(Cs, Explicaciones),
    ( Cs == [] -> Prompt = ""
    ; prompt_correccion(D, Prompt)
    ),
    findall(Line,
            (historial(D, Ronda, Accion, H2),
             format(string(Line), 'Ronda ~w | ~w: ~q', [Ronda,Accion,H2])),
            Cambios),
    length(Cs, N),
    Respuesta = _{ok:true, dataset:D, hechos:HechosTexto,
                  contradicciones:N, explicaciones:Explicaciones,
                  prompt:Prompt, historial:Cambios}.
