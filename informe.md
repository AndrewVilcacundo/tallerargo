# Informe de Práctica: Despliegue Progresivo con Argo Rollouts en Kubernetes

---

## 1. Portada

- **Universidad:** [Nombre de la Universidad]
- **Facultad / Carrera:** [Facultad / Ingeniería de Software / Sistemas]
- **Asignatura:** [Nombre de la Asignatura]
- **Estudiante:** Andrew Vilcacundo
- **Docente:** [Nombre del Docente]
- **Fecha:** 4 de diciembre de 2026

---

## 2. Objetivo de la Práctica

Implementar y validar un mecanismo de despliegue progresivo en Kubernetes mediante **Argo Rollouts**, aplicando las estrategias **Canary** (incrementos progresivos de tráfico con pausas y promoción manual) y **Blue Green** (entorno activo y de previsualización con promoción manual), demostrando la capacidad de detectar fallos en nuevas versiones y ejecutar un rollback seguro hacia la versión estable sin afectar a los usuarios.

---

## 3. Herramientas Utilizadas

- **Sistema Operativo:** Windows 11 (PowerShell)
- **Contenedores:** Docker Desktop (`29.5.2`)
- **Clúster Kubernetes:** Minikube (`v1.39.0`, Kubernetes `v1.37.0`)
- **CLI de Kubernetes:** `kubectl` (`v1.34.1`)
- **Controlador de Despliegue:** Argo Rollouts (`v1.10.2`, instalado en el namespace `argo-rollouts`)
- **Aplicación Demo:** Python 3.11 + Flask 3.1.0 (imágenes `demo-app:v1`, `demo-app:v2`, `demo-app:v2-broken`)

---

## 4. Desarrollo de la Estrategia Canary

Se configuró el recurso `Rollout` `demo-canary` en el namespace `rollouts-demo` con `replicas: 5`, lo que permite dividir el tráfico exactamente en incrementos del 20% por cada réplica actualizada:

- **Etapas configuradas:** 20% (pausa de 2 minutos) → 40% (pausa manual) → 60% (pausa de 2 minutos) → 80% (pausa manual) → 100%.
- **Nota técnica sobre distribución de tráfico:** Al no contar con un `trafficRouting` (como NGINX Ingress, Istio o SMI) configurado en el clúster, los porcentajes Canary representan una **distribución aproximada mediante réplicas** (`replicas: 5`, donde cada pod equivale al 20% de la capacidad total) y el `Service` de Kubernetes balancea las conexiones entre los pods disponibles.
- **Services:** `canary-stable-svc` (NodePort `30090`) y `canary-canary-svc` (ClusterIP).
- **Validación:**
  - Al desplegar `demo-app:v1`, los 5 pods iniciaron en estado `Running (1/1)` y `/health` respondió `{"status":"healthy","version":"v1"}`.
  - Al actualizar a `demo-app:v2`, Argo Rollouts escaló 1 pod nuevo (`UP-TO-DATE: 1`, 20%) manteniendo 4 pods de V1.
  - Mediante promoción manual se avanzó progresivamente por `2/5` (40%), `3/5` (60%), `4/5` (80%) hasta `5/5` (100%) en V2.

![V1 Desplegada](evidencias/01-v1-desplegada.png)

![Canary al 20%](evidencias/02-canary-20.png)

![Canary al 40%](evidencias/03-canary-40.png)

![Canary al 60%](evidencias/04-canary-60.png)

![Canary al 80%](evidencias/05-canary-80.png)

![Pausa y Promoción Manual](evidencias/06-canary-pausa-promocion.png)

![V2 Desplegada al 100% en Canary](evidencias/02-v2-canary-100.png)

---

## 5. Desarrollo de la Estrategia Blue Green

Se configuró el recurso `Rollout` `demo-bluegreen` con `replicas: 2` y `autoPromotionEnabled: false`:

- **Services:** `bluegreen-active-svc` (NodePort `30081`) para producción y `bluegreen-preview-svc` (NodePort `30082`) para pruebas previas.
- **Validación:**
  - Con V1 activa en `bluegreen-active-svc`, se desplegó V2 como versión Green.
  - Antes de promocionar, `http://localhost:8081/health` (Active) continuó respondiendo `v1`, mientras `http://localhost:8082/health` (Preview) respondió `v2`.
  - Tras ejecutar la promoción manual, el tráfico de producción en `bluegreen-active-svc` pasó a V2.

![Blue Green antes de la promoción](evidencias/07-bluegreen-antes.png)

![Blue Green después de la promoción](evidencias/08-bluegreen-despues.png)

---

## 6. Simulación del Problema

Para simular un fallo real en producción, se desplegó la imagen `demo-app:v2-broken` en `demo-canary`, cuyo endpoint `/health` retorna HTTP `500` (`{"status":"unhealthy","version":"v2-broken"}`).

El `readinessProbe` de Kubernetes detectó inmediatamente el fallo: el pod `demo-canary-54ff57bcb6-n8d67` permaneció en estado `0/1 Running` sin recibir tráfico, mientras los 4 pods saludables continuaron atendiendo las solicitudes (`AVAILABLE: 4`).

![Simulación de error V2-broken](evidencias/09-error-v2-broken.png)

---

## 7. Ejecución del Rollback

Al detectar el fallo en `v2-broken`, se ejecutó el rollback hacia `demo-app:v1` tanto en `demo-canary` como en `demo-bluegreen`:

- El pod defectuoso `demo-canary-54ff57bcb6-n8d67` pasó a estado `Terminating`.
- Se levantaron nuevamente los pods de V1 en estado `1/1 Running`, recuperando `AVAILABLE: 5` en Canary y `AVAILABLE: 2` en Blue Green.

![Ejecución de Rollback](evidencias/10-rollback-ejecutado.png)

![Recuperación completa de V1](evidencias/11-recuperacion-v1.png)

---

## 8. Resultados Obtenidos

- Ambos `Rollout` (`demo-canary` y `demo-bluegreen`) operaron de forma independiente en el namespace `rollouts-demo`.
- Canary permitió validar cada incremento del 20% con pausas automáticas y manuales.
- Blue Green permitió probar V2 en `bluegreen-preview-svc` antes de conmutar el tráfico de producción.
- El rollback restauró V1 sin pérdida de disponibilidad para los usuarios.

---

## 9. Conclusiones

1. Argo Rollouts amplía las capacidades nativas de Kubernetes `Deployment` permitiendo estrategias de liberación controlada como Canary y Blue Green.
2. La combinación de `readinessProbe` en `/health` con despliegues progresivos evita que versiones defectuosas reciban tráfico de producción.
3. La promoción manual y el rollback rápido reducen significativamente el riesgo operativo en entregas continuas.

---

## 10. Enlace al Repositorio GitHub

- Usuario: `AndrewVilcacundo`
- Repositorio: `https://github.com/AndrewVilcacundo/tallerargo`
