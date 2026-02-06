import pandas as pd


def clean(input1, input2):
    # 1. 读取两个数据文件
    df_contact = pd.read_csv(input1)
    df_other = pd.read_csv(input2)

    # 2. 基于 respondent_id / id 合并（只保留两边都有的）
    df = pd.merge(
        df_contact,
        df_other,
        left_on="respondent_id",
        right_on="id",
        how="inner"
    )

    # 3. 删除重复的 id 列
    df = df.drop(columns="id")

    # 4. 删除缺失值
    df = df.dropna()

    # 5. 删除 job 包含 insurance / Insurance 的行
    df = df[~df["job"].str.contains("insurance", case=False)]

    return df


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("input1", help="respondent_contact.csv")
    parser.add_argument("input2", help="respondent_other.csv")
    parser.add_argument("output", help="cleaned data file (CSV)")
    args = parser.parse_args()

    cleaned = clean(args.input1, args.input2)

    # 保存清洗后的数据
    cleaned.to_csv(args.output, index=False)

    # Task 3 要求：打印输出文件的 shape
    print("Output shape:", cleaned.shape)
