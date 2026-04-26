import pandas as pd
from sklearn import linear_model
from sklearn.metrics import r2_score
from sklearn.metrics import mean_absolute_error
data = pd.read_csv('Laptop_price.csv')

variabel = data.columns

x = data.drop(columns=['Brand','Price'])
y = data['Price']


reg = linear_model.LinearRegression()
reg.fit(x,y)
ypred = reg.predict(x)

print(f'koefisien = {reg.coef_}')
print(f'Intercept = {reg.intercept_}')

#print(f'panjang y_test = {len(y_test)}')
#print(f'panjang ypred = {len(ypred)}')

print(f'R^2 = {r2_score(y, ypred)}')
print(f'MSE = {mean_absolute_error(y,ypred)}')

print(f'Model: \n{variabel[-1]} = {round(reg.intercept_, 3)} + {round(reg.coef_[0], 3)} {variabel[1]} + {round(reg.coef_[1], 3)} {variabel[2]} + {round(reg.coef_[2], 3)} {variabel[3]} + {round(reg.coef_[3], 3)} {variabel[4]} + {round(reg.coef_[4], 3)} {variabel[5]}')
