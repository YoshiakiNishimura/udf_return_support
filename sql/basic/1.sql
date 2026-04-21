select return_func(fixed_bin) from t;
select return_func(var_bin) from t;

SELECT R.value
FROM t
CROSS APPLY return_func_stream(fixed_bin)AS R(value);
