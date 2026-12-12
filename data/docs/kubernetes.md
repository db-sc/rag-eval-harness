# Kubernetes

Kubernetes schedules containers onto a cluster of machines and keeps them running. You declare the desired state in manifests, such as a Deployment with three replicas, and controllers work continuously to make the cluster match it.

Services give a stable address to a changing set of pods. Ingress controllers route external traffic. ConfigMaps and Secrets keep configuration out of images.

Rolling updates replace pods gradually, while blue-green releases run the new version beside the old one and switch traffic in a single step, which makes rollback quick.

Resource requests and limits tell the scheduler how much CPU and memory each container needs, and the horizontal pod autoscaler adds replicas when load grows.
