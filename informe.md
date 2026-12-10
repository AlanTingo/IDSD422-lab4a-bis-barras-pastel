# Informe — Barras y pastel: reporte para gerencia (Práctica 4a-bis)

**Para:** Gerencia de RetailAndina S.A. · **De:** Equipo de Business Intelligence (Tingo Pérez Alan, GitHub: AlanTingo) · **Fecha:** 10/12/2026  
**Repositorio:** https://github.com/AlanTingo/IDSD422-lab4a-bis-barras-pastel · **Código:** `scripts/practica_barras_pastel.py`

## Resumen ejecutivo

Comparamos las dos regiones con dos bases: **días** registrados (frecuencia) y **dólares** vendidos (volumen), con los 280 registros de `ventas_diarias.csv` (5 sucursales × 56 días, 28/09–22/11/2026). La Sierra tiene más días (168, 60 %) porque tiene 3 sucursales frente a 2, y también más volumen total (266 792 USD, 51.8 %). Pero la **Costa vende más por día**: 2 212 USD frente a 1 588 USD (+39 %). Para comparar el desempeño entre regiones, gerencia debe mirar la venta media por día, no los días ni el total.

## 1. Tablas de frecuencia (base: días)

| Región | Frecuencia absoluta | Frecuencia relativa |
|---|---:|---:|
| Sierra | 168 | 0.60 |
| Costa | 112 | 0.40 |
| **Total** | **280** | **1.00** |

| Sucursal | Frecuencia absoluta | Frecuencia relativa |
|---|---:|---:|
| Quito Norte | 56 | 0.20 |
| Quito Sur | 56 | 0.20 |
| Cuenca | 56 | 0.20 |
| Guayaquil Centro | 56 | 0.20 |
| Guayaquil Norte | 56 | 0.20 |
| **Total** | **280** | **1.00** |

Las absolutas suman 280 y las relativas 1.0 (verificado con `assert` en el script). La frecuencia mide **cuántos días-sucursal hay registrados** en cada categoría, es decir, la cobertura del dato. **No mide cuánto se vende**: la Sierra tiene más días solo porque tiene una sucursal más.

## 2. Barras de días

<p><img src="figuras/barras_dias_region.png" width="49%"> <img src="figuras/barras_dias_sucursal.png" width="49%"></p>

**Región (base: días).** La Sierra tiene 168 días y la Costa 112: la barra de la Sierra es 1.5 veces la de la Costa, que es exactamente la razón 3 sucursales : 2 sucursales. Título con lo que se muestra, eje «Días registrados» y escala desde 0 (hasta 200).

**Sucursal (base: días).** Las cinco barras horizontales miden 56 días: la cobertura es completa y pareja, sin días faltantes. Barras horizontales porque los nombres son largos; eje de 0 a 60 días. Como todas empatan, el orden por magnitud no cambia la lectura.

## 3. Días vs. volumen

| Región | Días | % días | Ventas (USD) | % volumen | Venta media por día |
|---|---:|---:|---:|---:|---:|
| Sierra | 168 | 60.0 % | 266 792 | 51.8 % | 1 588.05 |
| Costa | 112 | 40.0 % | 247 784 | 48.2 % | 2 212.36 |
| **Total** | **280** | **100 %** | **514 576** | **100 %** | **1 837.77** |

**Base días:** la Sierra tiene más días (60 %). **Base dólares por día:** la Costa vende más, 2 212 USD por día frente a 1 588 USD. No coincide porque los días dependen del **número de sucursales** (la Sierra tiene 3 y la Costa 2), no del rendimiento: el 60 % de los días se convierte solo en el 51.8 % de los dólares, mientras la Costa, con el 40 % de los días, aporta el 48.2 %.

## 4. Barras de volumen (base: dólares)

<p><img src="figuras/barras_volumen_region.png" width="49%"> <img src="figuras/barras_volumen_sucursal.png" width="49%"></p>

**Región.** La Sierra suma 266 792 USD y la Costa 247 784 USD: diferencia de solo 19 008 USD (7 %), mucho menor que la diferencia de días (50 %). Eje «Ventas (USD)» con separador de miles y escala desde 0.

**Sucursal.** Ordenadas de mayor a menor: Guayaquil Centro (130 917) y Guayaquil Norte (116 867) lideran; Cuenca (72 471) es la última. Las dos sucursales de la Costa (oro) superan a las tres de la Sierra (azul). Horizontales por los nombres largos y ordenadas porque el mensaje es «quién vende más».

## 5. Pasteles

<p><img src="figuras/pastel_dias_region.png" width="40%"> <img src="figuras/pastel_volumen_sucursal.png" width="44%"></p>

**Pastel por región (base: días).** Muestra 60 % Sierra y 40 % Costa: con solo 2 categorías la proporción se lee bien, pero **no aporta nada nuevo** frente a las barras; es el mismo dato (168 y 112 días) en otro formato, y además puede confundirse con «participación en ventas».

**Pastel por sucursal (base: dólares).** Con 5 porciones no se comparan bien los tamaños: 22.7 % (Guayaquil Norte) y 21.1 % (Quito Norte) se ven casi iguales, y el ojo compara mal ángulos y áreas; hay que leer las etiquetas. En su lugar usaría las **barras horizontales ordenadas** de la sección 4, donde la longitud y el orden muestran el ranking de inmediato.

## 6. Interpretación para gerencia

**La Costa vende más por día: 2 212 USD por día-sucursal frente a 1 588 USD de la Sierra (+39 %).** La Sierra tiene más días (168 vs. 112) y más ventas totales (266 792 vs. 247 784 USD) solo porque tiene 3 sucursales y la Costa 2: contar días mide el tamaño de la red, no el rendimiento. Para comparar desempeño, gerencia debe usar la venta media por día; con ella, Guayaquil Centro es la sucursal más productiva y Cuenca la que más necesita atención. **Siempre hay que preguntar: ¿qué estás contando, días o dólares?**

## Checklist antes de entregar

- [x] Las tablas cierran en 280 y 1.0.
- [x] Los títulos dicen qué se muestra.
- [x] Los ejes tienen unidades.
- [x] Las barras arrancan en cero.
- [x] Las barras de sucursal están ordenadas y son horizontales.
- [x] El pastel de región tiene una frase de evaluación.
- [x] El pastel de sucursal tiene un diagnóstico.
- [x] Cada gráfico tiene 2–3 líneas de interpretación con cifras.
- [x] El código corre desde la raíz del repositorio.
- [x] Los gráficos están guardados en `figuras/`.

*Uso de IA: se usó Claude (Anthropic) como apoyo para el código y la redacción; los resultados se verificaron ejecutando el script.*
