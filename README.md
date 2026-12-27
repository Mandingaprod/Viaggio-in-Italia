# Italia

Guía de viaje para el celular. Se instala desde el navegador y funciona sin señal.

El contenido está cifrado (AES-GCM, clave derivada con PBKDF2). Sin la clave no se puede leer.

- `docs/` es el sitio que publica GitHub Pages.
- `fuente.cif` guarda el código y los datos, también cifrados.
- `publicar.py` arma y cifra todo. Con `python3 publicar.py abrir` se recuperan las fuentes.
- `fuentes/` tiene las tipografías Newsreader y Instrument Sans, con licencia OFL.

Para cambiar algo, crear `clave.txt` con la clave, correr `python3 publicar.py abrir`, editar `src/`, correr `python3 publicar.py` y subir los cambios.

Calles © colaboradores de OpenStreetMap (ODbL), vía OpenFreeMap. Costas y regiones de Natural Earth. Pronóstico de Open-Meteo.
