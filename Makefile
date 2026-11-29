.PHONY: install run-medical run-all run-pima train-optimized test clean help

help:
	@echo "DiabetesCare AI - Makefile Commands"
	@echo ""
	@echo "Available commands:"
	@echo "  make install         - Install all dependencies"
	@echo "  make run-medical     - Run professional medical interface"
	@echo "  make run-all         - Run all models interface"
	@echo "  make run-pima        - Run original Pima interface"
	@echo "  make train-optimized - Train optimized ensemble model"
	@echo "  make test            - Run tests"
	@echo "  make clean           - Clean temporary files"
	@echo "  make help            - Show this help message"

install:
	pip install -r requirements.txt

run-medical:
	streamlit run app_medical.py

run-all:
	streamlit run app_best_model.py

run-pima:
	streamlit run app.py

train-optimized:
	python train_optimized_model.py

test:
	python -m pytest tests/ -v

clean:
	find . -type d -name __pycache__ -exec rm -r {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type f -name ".DS_Store" -delete
