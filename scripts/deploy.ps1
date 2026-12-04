# Script de construcción y despliegue inicial (V1) en Minikube
docker build -t demo-app:v1 ./app/v1
docker build -t demo-app:v2 ./app/v2
docker build -t demo-app:v2-broken ./app/v2-broken

minikube image load demo-app:v1
minikube image load demo-app:v2
minikube image load demo-app:v2-broken

kubectl apply -f kubernetes/namespace.yaml
kubectl apply -f kubernetes/canary-services.yaml
kubectl apply -f kubernetes/canary-rollout.yaml
kubectl apply -f kubernetes/blue-green-services.yaml
kubectl apply -f kubernetes/blue-green-rollout.yaml

kubectl get rollouts,pods,svc -n rollouts-demo
