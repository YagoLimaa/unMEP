import json
import pandas as pd
import numpy as np

df = pd.read_json('data.json')

df_limpo = df[df['minutes'] > 0] #aqui estou removendo os valores dos minutos <= 0

ignoredRecords = df.shape[0] - df_limpo.shape[0]
ignoredRecords # Fazendo a verificação de quantas linhas foram ignorardas

totalMinutes = (
    df_limpo.groupby(['taskId','taskName']) # agrupando por taskId
      .agg(
          quantidade=('taskId', 'count'), # conta quantos registros iguais tem
          total_minutos=('minutes', 'sum') # soma os minutos para ter o total
      ).reset_index() # resetando só o index  para melhorar visualização
)
totalMinutes

mostWorkedTask = totalMinutes.loc[totalMinutes['total_minutos'].idxmax()].reset_index() # aqui estou somando os minutos por task e pegar o indice da maior soma e retornando a linha completa
mostWorkedTask

total = df_limpo['minutes'].sum() # pego a linha minuto e somo ela inteira
(df_limpo.groupby(['taskId', 'taskName'])['minutes'].sum() # faço o agrupamento por taskId e taskName e para cada grupo eu vou somando os minutes
/ total * 100).reset_index(name='percentual') # faço a divisão pelo total e multiplico por 100 apra ter o percentual e converto em um indice criando uma coluna e exibo

top3TasksPercentage = (
    df_limpo.groupby(['taskId', 'taskName'])['minutes'].sum()
    .sort_values(ascending=False)
    .head(3)
) # aqui to somando cada minuto de cada tarefa, ordeno do maior ao menor e pego as 3 primeiras da lista que vão ser as maiores

top3TasksPercentage = ((top3TasksPercentage / top3TasksPercentage.sum()) * 100).round(2).astype(str) + '%' # calculando a porcentagem e arredondei para ficar mais fácil
top3TasksPercentage = top3TasksPercentage.reset_index(name='percentual') # e jogando tudo em uma coluna nova
top3TasksPercentage

top3Employees = (# fiz a soma dos minutos de cada usuario com base no userId e Username. Ordernei e exibi apenas o 3
    df_limpo.groupby(['userId', 'userName'])['minutes'].sum()
    .sort_values(ascending=False)
    .head(3)
    .reset_index(name='minutes')
    )
top3Employees

mostDistinctUserOnTasks = (
    df_limpo.groupby(['userId', 'userName'])
    .agg(
        TarefasDiferentes=('taskId', 'nunique'),
        taskIds=('taskId', list)
    )
    .sort_values(by='TarefasDiferentes', ascending=False)
    .head(1)
    .reset_index()
)
mostDistinctUserOnTasks

tasks_json = (
    df_limpo.groupby(['taskId', 'taskName'])['minutes']
    .sum()
    .reset_index(name='totalMinutes')
    .sort_values(by=['totalMinutes', 'taskId'], ascending=[False, True])
)
tasks_json['percentage'] = tasks_json['totalMinutes'].apply(lambda minutes: f'{minutes / total * 100:.2f}%')

tasks = [
    {
        'taskId': int(row.taskId),
        'taskName': row.taskName,
        'totalMinutes': int(row.totalMinutes),
        'percentage': row.percentage,
    }
    for row in tasks_json.itertuples(index=False)
]

top3_tasks_percentage = [
    {
        'taskId': task['taskId'],
        'taskName': task['taskName'],
        'percentage': task['percentage'],
    }
    for task in tasks[:3]
]

employees_json = (
    df_limpo.groupby(['userId', 'userName'])['minutes']
    .sum()
    .reset_index(name='totalMinutes')
    .sort_values(by=['totalMinutes', 'userId'], ascending=[False, True])
    .head(3)
)

top3_employees = [
    {
        'userId': int(row.userId),
        'userName': row.userName,
        'totalMinutes': int(row.totalMinutes),
    }
    for row in employees_json.itertuples(index=False)
]

distinct_users_json = (
    df_limpo.groupby(['userId', 'userName'])['taskId']
    .agg(lambda task_ids: sorted(set(task_ids)))
    .reset_index(name='taskIds')
)
distinct_users_json['distinctTasks'] = distinct_users_json['taskIds'].apply(len)
distinct_users_json = distinct_users_json.sort_values(by=['distinctTasks', 'userId'], ascending=[False, True])

most_distinct_user = distinct_users_json.iloc[0]

output = {
    'totalMinutes': int(total),
    'tasks': tasks,
    'mostWorkedTask': tasks[0],
    'top3TasksPercentage': top3_tasks_percentage,
    'top3Employees': top3_employees,
    'mostDistinctUserOnTasks': {
        'userId': int(most_distinct_user.userId),
        'userName': most_distinct_user.userName,
        'distinctTasks': int(most_distinct_user.distinctTasks),
        'taskIds': [int(task_id) for task_id in most_distinct_user.taskIds],
    },
    'ignoredRecords': int(ignoredRecords),
}

with open('result.json', 'w', encoding='utf-8') as file:
    json.dump(output, file, ensure_ascii=False, indent=2)
    file.write('\n')
