import time
import requests
import json

# URL локального API Ollama
OLLAMA_URL = "http://localhost:11434/api/generate"

# Тестовые промты разной длины
test_prompts = [
    "Привет! Назови 3 главных правила правосудия.",
    "Напиши подробное эссе о том, как технологии могут помочь искоренить преступность в мире.",
    "Объясни концепцию справедливости простыми словами для ребенка."
]

def run_benchmark():
    print("=" * 60)
    print("🚀 Запуск бенчмарка для модели mlops-bot (Ollama)")
    print("=" * 60)

    for i, prompt in enumerate(test_prompts, 1):
        payload = {
            "model": "mlops-bot",
            "prompt": prompt,
            "stream": True
        }

        print(f"\n[Тест #{i}] Промт: \"{prompt[:40]}...\"")
        
        start_time = time.time()
        first_token_time = None
        token_count = 0
        
        try:
            response = requests.post(OLLAMA_URL, json=payload, stream=True)
            response.raise_for_status()

            for line in response.iter_lines():
                if line:
                    body = json.loads(line.decode('utf-8'))
                    
                    # Фиксируем время получения первого токена (TTFT)
                    if first_token_time is None and body.get("response"):
                        first_token_time = time.time()

                    if body.get("response"):
                        token_count += 1

                    if body.get("done", False):
                        total_time = time.time() - start_time
                        eval_count = body.get("eval_count", token_count)
                        eval_duration = body.get("eval_duration", 1) / 1e9 # в секундах
                        
                        ttft = (first_token_time - start_time) if first_token_time else 0
                        speed = eval_count / eval_duration if eval_duration > 0 else 0

                        print(f"  ⏱️  Время до 1-го токена (TTFT): {ttft:.3f} сек")
                        print(f"  📊 Всего сгенерировано токенов: {eval_count}")
                        print(f"  ⚡ Скорость генерации: {speed:.2f} токенов/сек")
                        print(f"  ⌛ Общее время запроса: {total_time:.3f} сек")
                        break
        except Exception as e:
            print(f"  ❌ Ошибка при запросе: {e}")

    print("\n" + "=" * 60)
    print("✅ Бенчмарк успешно завершен!")
    print("=" * 60)

if __name__ == "__main__":
    run_benchmark()