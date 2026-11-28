### manage.py 常用命令
|                命令                |              作用               |                         执行时机                         |
|:--------------------------------:|:-----------------------------:|:----------------------------------------------------:|
| python manage.py makemigrations  |      扫描所有模型变更，生成数据库迁移文件       |                    新增 / 修改模型字段后执行                    |
|     python manage.py migrate     | 执行迁移文件，将模型同步到 PostgreSQL 数据库  |                 makemigrations 之后执行                  |
| python manage.py createsuperuser | 创建管理员账号，用于登录 Django Admin 后台  |                      首次迁移完成后执行                       |
|      python manage.py check      |   检查项目代码、配置、模型是否存在语法 / 逻辑错误   |                     改完配置、模型后快速校验                     |
|      python manage.py shell      | 进入 Django 交互终端，可直接操作 ORM 测试数据 |                    调试模型、测试业务逻辑时用                     |
|  python manage.py collectstatic  |         收集所有静态资源到统一目录         |                   生产部署前执行，开发环境不需要                    |
|    python manage.py runserver    |        启动 WSGI 模式开发服务器        | 简单调试用，正式开发推荐用 uvicorn core.asgi:application --reload |