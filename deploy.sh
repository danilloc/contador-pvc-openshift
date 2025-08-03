#!/bin/bash

echo "📦 Rebuild da imagem no OKD..."
oc start-build contador-app --from-dir=. --follow

echo "🚀 Reiniciando o Deployment..."
oc rollout restart deployment/contador-app

echo "✅ Aplicação atualizada com sucesso!"