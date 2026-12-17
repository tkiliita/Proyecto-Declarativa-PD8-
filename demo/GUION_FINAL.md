# Consultas de la demostración

Desde la raíz de una copia nueva, abre `swipl -q -s prolog/cargar.pl`. Ejecuta cada consulta con su punto final. El programa guarda el historial de `dataset_ec` en esta copia. Cierra la aplicación mientras uses el intérprete.

## Ronda 0 · Obtener las explicaciones

```prolog
reemplazar(dataset_ec,0,'ia/respuestas/ronda0/dataset_ec.pl').
contradicciones(dataset_ec,Cs), explicar_todas(Cs,Ts).
explicar_todas([],Ts).
findall(X,contradiccion(dataset_ec,X),L), sort(L,Lista).
```

Aparecen dos alertas, una por día → mes y otra por mes → año. La segunda consulta las transforma en dos textos. La lista vacía produce `Ts = []`. La última consulta permite reproducir la escena de 4:03 antes de aplicar la corrección.

## Ronda 1 · Comprobar la persistencia

```prolog
reemplazar(dataset_ec,1,'ia/respuestas/ronda1/dataset_ec.pl').
historial(dataset_ec,1,retirado,H).
halt.
```

Pide más soluciones con `;` hasta ver los dos retiros. Vuelve a abrir `swipl -q -s prolog/cargar.pl`.

```prolog
findall(H,desc(dataset_ec,H),L), length(L,N).
contradicciones(dataset_ec,Cs).
historial(dataset_ec,1,retirado,H).
```

Quedan 14 hechos, `Cs = []` y el historial conserva los dos retiros. Repetir ambas rondas en la misma base añade entradas al historial.

## Ruta, negación y consultas por rol

```prolog
ruta(dataset_ec,dpa_parroq,dpa_provin,[dpa_parroq],Camino).
\+ memberchk(dpa_canton,[dpa_parroq]).
desc(dataset_ec,rol(C,dimension)).
desc(dataset_ec,rol(area_ha,R)).
desc(dataset_ec,rol(C,medida)).
halt.
```

La ruta devuelve `[dpa_canton,dpa_provin]`. El cantón aún no está en la lista de visitados. La consulta de dimensiones admite siete soluciones con `;`, entre ellas `anio_report`, que la referencia clasifica como atributo. Las últimas dos consultas de rol devuelven `R = medida` y `C = area_ha`.

[Ver los ocho fragmentos](MINUTAJES_VIDEO_FINAL.md) · [Ejemplo de práctica con otro identificador](consultas_video.pl)
