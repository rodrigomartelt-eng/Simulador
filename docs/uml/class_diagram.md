# UML Class Diagram

```mermaid
classDiagram
    class BasePropagationModel {
        <<abstract>>
        +calculate_path_loss(frequency_mhz, distance_km, **kwargs)
        -_validate_positive(value, label)
        name
    }

    class FreeSpaceModel {
        +calculate_path_loss(frequency_mhz, distance_km, **kwargs)
    }

    class OkumuraModel {
        +calculate_path_loss(frequency_mhz, distance_km, hb_m, hm_m, environment)
    }

    class Cost231Model {
        +calculate_path_loss(frequency_mhz, distance_km, hb_m, hm_m, environment)
    }

    class PropagationFactory {
        +create(model_name)
    }

    class SimulationService {
        +run(params)
    }

    class SimulationParams {
        model_name
        frequency_mhz
        distance_km
        tx_power_dbm
        noise_density_dbm_hz
        bandwidth_hz
        environment
        hb_m
        hm_m
    }

    class SimulationRepository {
        +save_simulation(data)
        +get_all_simulations()
        +get_simulation_by_id(sim_id)
    }

    class PDFGenerator {
        +generate(output_path, title, summary_stats, simulations, chart_paths)
    }

    BasePropagationModel <|-- FreeSpaceModel
    BasePropagationModel <|-- OkumuraModel
    BasePropagationModel <|-- Cost231Model

    PropagationFactory --> BasePropagationModel
    SimulationService --> BasePropagationModel
    SimulationService --> SimulationParams
    SimulationRepository ..> SimulationService
    PDFGenerator ..> SimulationRepository
```
