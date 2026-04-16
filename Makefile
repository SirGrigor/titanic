.PHONY: setup data notebook clean submit

setup:
	uv sync

data:
	mkdir -p data/raw
	kaggle competitions download -c titanic -p data/raw
	cd data/raw && unzip -o titanic.zip && rm -f titanic.zip

notebook:
	uv run jupyter notebook --notebook-dir=notebooks

clean:
	rm -rf data/processed/* models/* submissions/*

submit:
	@echo "Usage: make submit FILE=submissions/your_file.csv MSG='your message'"
	@test -n "$(FILE)" && kaggle competitions submit -c titanic -f $(FILE) -m "$(MSG)" || true
