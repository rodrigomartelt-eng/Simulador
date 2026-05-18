# UML Sequence Diagram

```mermaid
sequenceDiagram
    actor User
    participant CLI as main.py
    participant Factory as PropagationFactory
    participant Model as BasePropagationModel
    participant Service as SimulationService
    participant Repo as SimulationRepository

    User->>CLI: Selecciona simulacion individual
    CLI->>Factory: create(model_name)
    Factory-->>CLI: model instance
    CLI->>Service: run(params)
    Service->>Model: calculate_path_loss(...)
    Model-->>Service: path_loss_db
    Service-->>CLI: results
    CLI->>Repo: save_simulation(results)
    Repo-->>CLI: sim_id
    CLI-->>User: muestra resultados
```
