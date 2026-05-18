# Wireless Link Simulator

**Wireless Link Simulator** es una plataforma academica y cientifica para simular enlaces inalambricos, analizar propagacion de senal y evaluar desempeno RF con modelos clasicos. El proyecto integra diseno orientado a objetos, computo numerico, analisis batch, persistencia de datos y generacion automatizada de reportes.

[![Python](https://img.shields.io/badge/Python-3.12%2B-blue)](https://www.python.org/)
![Cobertura](https://img.shields.io/badge/Cobertura-98%25-brightgreen)
![Tests](https://img.shields.io/badge/Tests-28%20passed-success)
![Estado](https://img.shields.io/badge/Estado-Estable-success)
![Licencia](https://img.shields.io/badge/Licencia-MIT-lightgrey)

---

## Comandos de ejecución:
 - inciar el programa: python -m src.main
 - Inicar el test: pytest
## 1. Introduccion general

Un simulador de enlaces inalambricos es una herramienta que permite modelar la transmision de senal entre un transmisor y un receptor, considerando atenuacion, ruido y limitaciones del canal. En telecomunicaciones, estos simuladores se usan para evaluar cobertura, calidad de servicio y capacidades teoricas en distintos escenarios.

Conceptos clave incluidos en este proyecto:
- **Propagacion de senal:** fenomenos fisicos que afectan la potencia recibida en funcion de la distancia, frecuencia y entorno.
- **Path Loss:** perdida por trayectoria debida a dispersion y obstrucciones; se modela con ecuaciones empiricas o teoricas.
- **SNR:** relacion entre potencia util y ruido; indica calidad del enlace.
- **BER:** probabilidad de error de bit; mide la confiabilidad de la transmision.
- **Capacidad de Shannon:** limite teorico de bits por segundo que el canal puede transportar con un SNR dado.
- **Modelos de propagacion:** ecuaciones estandarizadas como Free Space, Okumura-Hata y COST-231.

Este simulador incluye los modelos clasicos mas usados en planeamiento celular y permite comparar resultados bajo las mismas condiciones de entrada. El objetivo es didactico y profesional: estudiar teoria, validar formulas y generar reportes listos para exposiciones universitarias.

---

## 2. Arquitectura general

El sistema sigue una arquitectura modular orientada a servicios, separando claramente la logica matematica, la persistencia de datos y la presentacion de resultados.

```
Usuario -> main.py -> simulation_service -> propagation_model
                                  |
                                  v
                               database
                                  |
                                  v
                           pandas_analysis
                                  |
                                  v
                            matplotlib
                                  |
                                  v
                             pdf_report
```

**Flujo principal**
1. El usuario ingresa parametros en el CLI.
2. `main.py` crea el modelo mediante la Factory.
3. `simulation_service` ejecuta el flujo matematico.
4. Los resultados se guardan en SQLite.
5. Pandas analiza en batch y Matplotlib genera graficas.
6. ReportLab construye un PDF con tablas y figuras.

---

## 3. Programacion orientada a objetos

### Herencia
Los modelos concretos heredan de `BasePropagationModel`, que define la interfaz comun `calculate_path_loss()`.

```python
# BasePropagationModel define la interfaz y la validacion
class BasePropagationModel(ABC):
    @abstractmethod
    def calculate_path_loss(self, frequency_mhz, distance_km, **kwargs):
        pass
```

### Polimorfismo
`SimulationService` puede trabajar con cualquier modelo sin cambiar su logica interna:

```python
model = PropagationFactory().create("okumura")
service = SimulationService(model)
result = service.run(params)
```

### Encapsulamiento
Cada modulo se concentra en una responsabilidad: modelos calculan path loss, servicios calculan SNR/BER/capacidad, el repositorio persiste, y los charts visualizan.

### Abstraccion
`BasePropagationModel` actua como contrato, ocultando detalles de cada modelo concreto.

---

## 4. Factory Pattern

El Factory Pattern centraliza la creacion de modelos y evita condicionales dispersos.

**Problema que resuelve**
- Permite agregar nuevos modelos sin modificar el flujo del simulador.
- Garantiza que todos los modelos cumplen el contrato de la clase base.

**Implementacion**
El modulo [src/factory/propagation_factory.py](src/factory/propagation_factory.py) mapea nombres a clases:

```python
class PropagationFactory:
    _registry = {
        "free_space": FreeSpaceModel,
        "okumura": OkumuraModel,
        "cost231": Cost231Model,
    }

    def create(self, model_name: str):
        return self._registry[model_name]()
```

---

## 5. Explicacion de cada modulo

### base_model.py
- Define la clase abstracta `BasePropagationModel`.
- `_validate_positive` valida que frecuencia y distancia sean positivas.
- `@abstractmethod` obliga a implementar `calculate_path_loss()`.

### free_space.py
- Implementa la ecuacion FSPL.
- Modelo teorico para linea de vista.

### okumura.py
- Implementa Okumura-Hata con correcciones urban/suburban/rural.
- Modelo empirico para planeamiento macrocelular.

### cost231.py
- Extiende Hata para frecuencias mayores.
- Incluye constante C para entornos metropolitanos.

### snr_service.py
- Calcula potencia de ruido y SNR.
- Convierte entre escala lineal y dB.

### shannon_service.py
- Implementa la capacidad de Shannon.
- Estima limite teorico del canal.

### ber_service.py
- Calcula BER usando funcion erfc.
- BER decrece al aumentar SNR.

### simulation_service.py
- Orquesta el flujo completo.
- Integra modelo, SNR, BER y capacidad.
- Devuelve un diccionario listo para persistir.

### pandas_analysis.py
- Ejecuta simulaciones batch.
- Genera DataFrames y estadisticas.
- Exporta CSV.

### matplotlib_charts.py
- Genera graficas PNG.
- Incluye curvas BER vs SNR, capacidad y path loss.
- En tests se usa backend Agg para evitar GUI.

### repository.py
- CRUD basico sobre SQLite.
- Uso de context managers para evitar ResourceWarning.

### pdf_generator.py
- Genera reportes PDF con tablas y graficas.
- Usa ReportLab.

### main.py
- CLI interactiva.
- Validaciones de entrada.
- Llamadas a servicios y reportes.

---

## 6. Matematicas y telecomunicaciones

### Free Space Path Loss
$$
FSPL(dB) = 32.45 + 20\log_{10}(d_{km}) + 20\log_{10}(f_{MHz})
$$

Variables:
- $d_{km}$: distancia en km
- $f_{MHz}$: frecuencia en MHz

Interpretacion: a mayor distancia o frecuencia, mayor perdida.

### Okumura-Hata
$$
L = 69.55 + 26.16\log_{10}(f) - 13.82\log_{10}(h_b) - a(h_m)
    + (44.9 - 6.55\log_{10}(h_b))\log_{10}(d)
$$

Variables:
- $h_b$: altura antena base
- $h_m$: altura antena movil

### COST-231
$$
L = 46.3 + 33.9\log_{10}(f) - 13.82\log_{10}(h_b) - a(h_m)
    + (44.9 - 6.55\log_{10}(h_b))\log_{10}(d) + C
$$

### SNR
$$
SNR(dB) = P_{tx}(dBm) - L_{path}(dB) - N(dBm)
$$

### Potencia de ruido
$$
N(dBm) = N_0(dBm/Hz) + 10\log_{10}(B)
$$

### Capacidad de Shannon
$$
C = B\log_2(1 + SNR_{linear})
$$

### BER
$$
BER = 0.5\,\mathrm{erfc}(\sqrt{SNR_{linear}})
$$

---

## 7. Uso de librerias

| Libreria | Uso en el proyecto |
|---|---|
| NumPy | Logaritmos, potencias y calculos vectorizados |
| Pandas | Batch simulations y estadisticas descriptivas |
| Matplotlib | Graficas PNG para reportes |
| SQLite | Persistencia local de simulaciones |
| ReportLab | Generacion de reportes PDF |
| Pytest | Validacion automatica de formulas |

---

## 8. Testing

La suite incluye tests unitarios e integracion.
- **Unit tests:** validan formulas y funciones individuales.
- **Integration tests:** validan flujos completos y persistencia.
- **Coverage:** indica el porcentaje de codigo ejecutado por los tests. Un 98% es considerado excelente en proyectos academicos.

Ejemplo de test de BER:

```python
def test_ber_decreases_with_snr():
    ber_low = BERService.calculate_ber(0.0)
    ber_high = BERService.calculate_ber(10.0)
    assert ber_high < ber_low
```

---

## 9. Flujo completo de una simulacion

1. Usuario ingresa datos en CLI.
2. `main.py` valida entradas.
3. `PropagationFactory` crea el modelo.
4. `SimulationService` calcula path loss.
5. `SNRService` calcula SNR.
6. `BERService` calcula BER.
7. `ShannonService` calcula capacidad.
8. `SimulationRepository` guarda resultados.
9. `PandasAnalysis` resume batch.
10. `MatplotlibCharts` genera graficas.
11. `PDFGenerator` crea el reporte PDF.

---

## 10. Ejemplo real paso a paso

Parametros:
- Frequency: 900 MHz
- Distance: 2 km
- TX Power: 43 dBm
- Noise Density: -174 dBm/Hz
- Bandwidth: 10 MHz
- Environment: urban
- Model: COST231

Interpretacion:
- El path loss se calcula con COST-231.
- Con el ruido y la potencia, se estima SNR.
- Con SNR, se obtiene BER y capacidad teorica.

Resultados esperados (aprox.):
- Path Loss: ~136 dB
- SNR: ~11 dB
- BER: ~2e-7
- Capacidad: ~3.7e7 bps

---

## 11. Explicacion de graficas

- **BER vs SNR:** muestra la mejora de confiabilidad cuando el SNR aumenta.
- **Capacity vs Distance:** la capacidad disminuye al aumentar la distancia.
- **Path Loss vs Distance:** la perdida aumenta con la distancia.
- **Coverage comparison:** compara la atenuacion entre modelos.

---

## 12. Base de datos SQLite

Tabla principal: `simulations`

| Campo | Tipo | Descripcion |
|---|---|---|
| id | INTEGER | Identificador unico |
| model | TEXT | Modelo de propagacion |
| frequency_mhz | REAL | Frecuencia en MHz |
| distance_km | REAL | Distancia en km |
| tx_power_dbm | REAL | Potencia TX |
| noise_density_dbm_hz | REAL | Densidad de ruido |
| bandwidth_hz | REAL | Ancho de banda |
| environment | TEXT | Tipo de entorno |
| hb_m | REAL | Altura base |
| hm_m | REAL | Altura movil |
| path_loss_db | REAL | Perdidа por trayectoria |
| snr_db | REAL | Relacion SNR |
| ber | REAL | Tasa de error |
| capacity_bps | REAL | Capacidad |
| created_at | TEXT | Timestamp UTC |

**ResourceWarning:** se evita usando context managers en las conexiones SQLite.

---

## 13. Conclusiones tecnicas

- Se aplicaron patrones de diseno y OOP.
- Se integraron modelos RF reales.
- Se implemento persistencia reproducible.
- Se documentaron y validaron formulas con tests.

---

## 14. Posibles mejoras futuras

- GUI de escritorio
- API REST para simulaciones remotas
- Integracion con mapas reales
- Soporte LTE/5G
- Docker y despliegue cloud

---

## 15. UML

- Diagrama de clases: [docs/uml/class_diagram.md](docs/uml/class_diagram.md)
- Diagrama de secuencia: [docs/uml/sequence_diagram.md](docs/uml/sequence_diagram.md)

---

## 16. Capturas

![CLI Output](docs/screenshots/cli.png)
![Charts](docs/screenshots/charts.png)
![PDF Report](docs/screenshots/report.pdf)

---

## 17. Autor
Nombre Apellido
