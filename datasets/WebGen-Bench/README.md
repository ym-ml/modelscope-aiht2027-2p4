---
license: mit
task_categories:
- text-generation
tags:
- code-generation
- llm-agents
- benchmark
- website-generation
language:
- en
dataset_info:
  features:
  - name: id
    dtype: string
  - name: instruction
    dtype: string
  - name: Category
    struct:
    - name: primary_category
      dtype: string
    - name: subcategories
      sequence: string
  - name: application_type
    dtype: string
  - name: ui_instruct
    list:
    - name: task
      dtype: string
    - name: expected_result
      dtype: string
    - name: task_category
      struct:
      - name: primary_category
        dtype: string
      - name: subcategories
        sequence: string
  splits:
  - name: train
    num_bytes: 4038022
    num_examples: 6667
  - name: test
    num_bytes: 244776
    num_examples: 101
  download_size: 1566240
  dataset_size: 4282798
configs:
- config_name: default
  data_files:
  - split: train
    path: data/train-*
  - split: test
    path: data/test-*
---

# WebGen-Bench

WebGen-Bench is created to benchmark LLM-based agent's ability to generate websites from scratch. The dataset is introduced in [WebGen-Bench: Evaluating LLMs on Generating Interactive and Functional Websites from Scratch](https://huggingface.co/papers/2505.03733). It contains 101 instructions and 647 test cases. It also has a training set of 6667 instructions, named WebGen-Instruct.

The code for evaluation as well as the training code and data are released at [WebGen-Bench (Github)](https://github.com/mnluzimu/WebGen-Bench)

## Categories

![image/png](https://cdn-uploads.huggingface.co/production/uploads/64b0bfef2f2f9c345b87e673/VlWePIvovxYgc8dEXrIBW.png)

## Data Curation and Testing Pipelines

![image/png](https://cdn-uploads.huggingface.co/production/uploads/64b0bfef2f2f9c345b87e673/cKB8bKwn4HsiwZA1QXwsg.png)

## Sample Usage

You can load the dataset using the `datasets` library:

```python
from datasets import load_dataset

# Load the full dataset
dataset = load_dataset("luzimu/WebGen-Bench")

# Access the training split (WebGen-Instruct)
train_data = dataset["train"]
print(f"Number of training examples: {len(train_data)}")
print("First training example:")
print(train_data[0])

# Access the test split
test_data = dataset["test"]
print(f"Number of test examples: {len(test_data)}")
print("First test example:")
print(test_data[0])
```

## Citation

If you find our project useful, please cite:

```
@misc{lu2025webgenbenchevaluatingllmsgenerating,
      title={WebGen-Bench: Evaluating LLMs on Generating Interactive and Functional Websites from Scratch}, 
      author={Zimu Lu and Yunqiao Yang and Houxing Ren and Haotian Hou and Han Xiao and Ke Wang and Weikang Shi and Aojun Zhou and Mingjie Zhan and Hongsheng Li},
      year={2025},
      eprint={2505.03733},
      archivePrefix={arXiv},
      primaryClass={cs.CL},
      url={https://arxiv.org/abs/2505.03733}, 
}

@misc{lu2025webgenagentenhancinginteractivewebsite,
      title={WebGen-Agent: Enhancing Interactive Website Generation with Multi-Level Feedback and Step-Level Reinforcement Learning}, 
      author={Zimu Lu and Houxing Ren and Yunqiao Yang and Ke Wang and Zhuofan Zong and Junting Pan and Mingjie Zhan and Hongsheng Li},
      year={2025},
      eprint={2509.22644},
      archivePrefix={arXiv},
      primaryClass={cs.CL},
      url={https://arxiv.org/abs/2509.22644}, 
}
```