import pandas as pd

def transform_data(data):
    df = pd.DataFrame(data)

    # Keep only useful columns
    df = df[['userId', 'id', 'title']]

    # Rename columns
    df.rename(columns={
        'userId': 'user_id',
        'id': 'post_id'
    }, inplace=True)
    
    df.to_csv("data/cleaned_data.csv", index=False)
    df.drop_duplicates(subset=["post_id"], inplace=True)

    return df