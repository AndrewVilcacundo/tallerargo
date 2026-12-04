# Despliegue Progresivo con Argo Rollouts en Kubernetes

Proyecto práctico de implementación y validación de estrategias de despliegue progresivo (**Canary** y **Blue Green**) utilizando **Argo Rollouts** sobre **Minikube** y **Docker** en Windows 11.

## Estructura del Proyecto

- `app/v1/`: Aplicación web Flask (versión estable V1, interfaz azul, endpoint `/health` -> HTTP 200).
- `app/v2/`: Aplicación web Flask (nueva versión V2, interfaz verde esmeralda, endpoint `/health` -> HTTP 200).
- `app/v2-broken/`: Versión simulada con fallo en `/health` (HTTP 500) para pruebas de rollback.
- `kubernetes/`: Manifiestos de Namespace, Services y Rollouts para Canary y Blue Green.
- `scripts/deploy.ps1`: Script de construcción de imágenes y despliegue inicial.
- `evidencias/`: Capturas de pantalla reales de las pruebas realizadas.
- `informe.md`: Informe universitario completo de la práctica.
