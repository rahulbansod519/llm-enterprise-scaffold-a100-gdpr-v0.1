# Operator Skeleton

This folder contains the CRD for `LLMDeployment`. Implement a controller (Go/Kubebuilder)
that reconciles `LLMDeployment` resources into:
- A `vllm-server` Helm release (or Deployment)
- A `llm-gateway` routing entry
- Quotas and autoscaling based on `spec.scaling`

For now, apply the CRD and use Helm values to manage deployments.
