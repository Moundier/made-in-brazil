db_config = {
    "datasource": {
        "port": 5433,
        "username": "postgres",
        "password": "postgres",
    },

    "files": {
        "paths": [
            "./app/assets/caol.txt",
            "./app/assets/pnip_state_of_union.txt",
        ],
    },

    "base": {
        "url": "http://127.0.0.1:8080",
    },

    "ollama": {
        "base_url": "http://localhost:11434/api/chat",
        "model": {
            "name": "gemini",
            "temperature": 0.0,
        },
    },

    "embedding": {
        "model": "",
    },
}
