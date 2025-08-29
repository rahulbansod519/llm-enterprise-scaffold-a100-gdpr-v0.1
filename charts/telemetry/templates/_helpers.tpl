{{- define "telemetry.name" -}}telemetry{{- end -}}
{{- define "telemetry.fullname" -}}{{ include "telemetry.name" . }}-{{ .Release.Name }}{{- end -}}
