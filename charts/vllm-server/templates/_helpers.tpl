{{- define "vllm-server.name" -}}vllm-server{{- end -}}
{{- define "vllm-server.fullname" -}}{{ include "vllm-server.name" . }}-{{ .Release.Name }}{{- end -}}
