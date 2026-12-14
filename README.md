# مكتبة nomad للغة APL

مكتبة nomad للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `nomad`.

## التثبيت

```
عمار مكتبة تحميل nomad
```

أو من داخل مشروعك:

```apl
استورد nomad
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `nomad`، فلازم تكون متسطبة:

```
pip install python-nomad
```

## الكلمات اللي بتضيفها

**189 عنصراً عربياً** (الدوال: 151، الثوابت: 38).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نوماد_ابي_أساس_ريكويستير` | `nomad.api.base.Requester` | دالة |
| `نوماد_ابي_أساس_ريكويستير_ريكويست` | `nomad.api.base.Requester.request` | دالة |
| `نوماد_ابي_اجينت_اجينت` | `nomad.api.agent.Agent` | دالة |
| `نوماد_ابي_اجينت_اجينت_اربط_اجينت` | `nomad.api.agent.Agent.join_agent` | دالة |
| `نوماد_ابي_اجينت_اجينت_جلب_اجينت` | `nomad.api.agent.Agent.get_agent` | دالة |
| `نوماد_ابي_اجينت_اجينت_جلب_سيرفيرس` | `nomad.api.agent.Agent.get_servers` | دالة |
| `نوماد_ابي_اجينت_اجينت_جلب_ميمبيرس` | `nomad.api.agent.Agent.get_members` | دالة |
| `نوماد_ابي_اجينت_اجينت_حدّث_سيرفيرس` | `nomad.api.agent.Agent.update_servers` | دالة |
| `نوماد_ابي_اجينت_اجينت_فورك_ليف` | `nomad.api.agent.Agent.force_leave` | دالة |
| `نوماد_ابي_اكل_اكل` | `nomad.api.acl.Acl` | دالة |
| `نوماد_ابي_اكل_اكل_إنشاء_بوليسي` | `nomad.api.acl.Acl.create_policy` | دالة |
| `نوماد_ابي_اكل_اكل_إنشاء_توكين` | `nomad.api.acl.Acl.create_token` | دالة |
| `نوماد_ابي_اكل_اكل_احذف_بوليسي` | `nomad.api.acl.Acl.delete_policy` | دالة |
| `نوماد_ابي_اكل_اكل_احذف_توكين` | `nomad.api.acl.Acl.delete_token` | دالة |
| `نوماد_ابي_اكل_اكل_جلب_بوليسي` | `nomad.api.acl.Acl.get_policy` | دالة |
| `نوماد_ابي_اكل_اكل_جلب_بوليسيس` | `nomad.api.acl.Acl.get_policies` | دالة |
| `نوماد_ابي_اكل_اكل_جلب_توكين` | `nomad.api.acl.Acl.get_token` | دالة |
| `نوماد_ابي_اكل_اكل_جلب_توكينس` | `nomad.api.acl.Acl.get_tokens` | دالة |
| `نوماد_ابي_اكل_اكل_جلب_سيلف_توكين` | `nomad.api.acl.Acl.get_self_token` | دالة |
| `نوماد_ابي_اكل_اكل_جينيرات_بوتستراب` | `nomad.api.acl.Acl.generate_bootstrap` | دالة |
| `نوماد_ابي_اكل_اكل_حدّث_بوليسي` | `nomad.api.acl.Acl.update_policy` | دالة |
| `نوماد_ابي_اكل_اكل_حدّث_توكين` | `nomad.api.acl.Acl.update_token` | دالة |
| `نوماد_ابي_الوكاتيون_الوكاتيون` | `nomad.api.allocation.Allocation` | دالة |
| `نوماد_ابي_الوكاتيون_الوكاتيون_إيقاف_الوكاتيون` | `nomad.api.allocation.Allocation.stop_allocation` | دالة |
| `نوماد_ابي_الوكاتيون_الوكاتيون_جلب_الوكاتيون` | `nomad.api.allocation.Allocation.get_allocation` | دالة |
| `نوماد_ابي_الوكاتيونس_الوكاتيونس` | `nomad.api.allocations.Allocations` | دالة |
| `نوماد_ابي_الوكاتيونس_الوكاتيونس_جلب_الوكاتيونس` | `nomad.api.allocations.Allocations.get_allocations` | دالة |
| `نوماد_ابي_جوب_جوب` | `nomad.api.job.Job` | دالة |
| `نوماد_ابي_جوب_جوب_بلان_جوب` | `nomad.api.job.Job.plan_job` | دالة |
| `نوماد_ابي_جوب_جوب_بيريوديك_جوب` | `nomad.api.job.Job.periodic_job` | دالة |
| `نوماد_ابي_جوب_جوب_جلب_الوكاتيونس` | `nomad.api.job.Job.get_allocations` | دالة |
| `نوماد_ابي_جوب_جوب_جلب_جوب` | `nomad.api.job.Job.get_job` | دالة |
| `نوماد_ابي_جوب_جوب_جلب_ديبلويمينت` | `nomad.api.job.Job.get_deployment` | دالة |
| `نوماد_ابي_جوب_جوب_جلب_ديبلويمينتس` | `nomad.api.job.Job.get_deployments` | دالة |
| `نوماد_ابي_جوب_جوب_جلب_سوماري` | `nomad.api.job.Job.get_summary` | دالة |
| `نوماد_ابي_جوب_جوب_جلب_فيرسيونس` | `nomad.api.job.Job.get_versions` | دالة |
| `نوماد_ابي_جوب_جوب_جلب_يفالواتيونس` | `nomad.api.job.Job.get_evaluations` | دالة |
| `نوماد_ابي_جوب_جوب_ديريجيستير_جوب` | `nomad.api.job.Job.deregister_job` | دالة |
| `نوماد_ابي_جوب_جوب_ديسباتش_جوب` | `nomad.api.job.Job.dispatch_job` | دالة |
| `نوماد_ابي_جوب_جوب_ريجيستير_جوب` | `nomad.api.job.Job.register_job` | دالة |
| `نوماد_ابي_جوب_جوب_ريفيرت_جوب` | `nomad.api.job.Job.revert_job` | دالة |
| `نوماد_ابي_جوب_جوب_ستابل_جوب` | `nomad.api.job.Job.stable_job` | دالة |
| `نوماد_ابي_جوب_جوب_يفالوات_جوب` | `nomad.api.job.Job.evaluate_job` | دالة |
| `نوماد_ابي_جوبس_جوبس` | `nomad.api.jobs.Jobs` | دالة |
| `نوماد_ابي_جوبس_جوبس_بارس` | `nomad.api.jobs.Jobs.parse` | دالة |
| `نوماد_ابي_جوبس_جوبس_جلب_جوبس` | `nomad.api.jobs.Jobs.get_jobs` | دالة |
| `نوماد_ابي_جوبس_جوبس_ريجيستير_جوب` | `nomad.api.jobs.Jobs.register_job` | دالة |
| `نوماد_ابي_ديبلويمينت_ديبلويمينت` | `nomad.api.deployment.Deployment` | دالة |
| `نوماد_ابي_ديبلويمينت_ديبلويمينت_باوس_ديبلويمينت` | `nomad.api.deployment.Deployment.pause_deployment` | دالة |
| `نوماد_ابي_ديبلويمينت_ديبلويمينت_بروموت_ديبلويمينت_جراوبس` | `nomad.api.deployment.Deployment.promote_deployment_groups` | دالة |
| `نوماد_ابي_ديبلويمينت_ديبلويمينت_بروموت_ديبلويمينت_كل` | `nomad.api.deployment.Deployment.promote_deployment_all` | دالة |
| `نوماد_ابي_ديبلويمينت_ديبلويمينت_جلب_ديبلويمينت` | `nomad.api.deployment.Deployment.get_deployment` | دالة |
| `نوماد_ابي_ديبلويمينت_ديبلويمينت_جلب_ديبلويمينت_الوكاتيونس` | `nomad.api.deployment.Deployment.get_deployment_allocations` | دالة |
| `نوماد_ابي_ديبلويمينت_ديبلويمينت_ديبلويمينت_الوكاتيون_هيلث` | `nomad.api.deployment.Deployment.deployment_allocation_health` | دالة |
| `نوماد_ابي_ديبلويمينت_ديبلويمينت_فيل_ديبلويمينت` | `nomad.api.deployment.Deployment.fail_deployment` | دالة |
| `نوماد_ابي_ديبلويمينتس_ديبلويمينتس` | `nomad.api.deployments.Deployments` | دالة |
| `نوماد_ابي_ديبلويمينتس_ديبلويمينتس_جلب_ديبلويمينتس` | `nomad.api.deployments.Deployments.get_deployments` | دالة |
| `نوماد_ابي_ريجيونس_ريجيونس` | `nomad.api.regions.Regions` | دالة |
| `نوماد_ابي_ريجيونس_ريجيونس_جلب_ريجيونس` | `nomad.api.regions.Regions.get_regions` | دالة |
| `نوماد_ابي_ستاتوس_بيرس` | `nomad.api.status.Peers` | دالة |
| `نوماد_ابي_ستاتوس_بيرس_جلب_بيرس` | `nomad.api.status.Peers.get_peers` | دالة |
| `نوماد_ابي_ستاتوس_ستاتوس` | `nomad.api.status.Status` | دالة |
| `نوماد_ابي_ستاتوس_ليدير` | `nomad.api.status.Leader` | دالة |
| `نوماد_ابي_ستاتوس_ليدير_جلب_ليدير` | `nomad.api.status.Leader.get_leader` | دالة |
| `نوماد_ابي_سكالينج_سكالينج` | `nomad.api.scaling.Scaling` | دالة |
| `نوماد_ابي_سكالينج_سكالينج_جلب_سكالينج_بوليسي` | `nomad.api.scaling.Scaling.get_scaling_policy` | دالة |
| `نوماد_ابي_سكالينج_سكالينج_جلب_سكالينج_بوليسيس` | `nomad.api.scaling.Scaling.get_scaling_policies` | دالة |
| `نوماد_ابي_سيرتش_سيرتش` | `nomad.api.search.Search` | دالة |
| `نوماد_ابي_سيرتش_سيرتش_سيرتش` | `nomad.api.search.Search.search` | دالة |
| `نوماد_ابي_سيرتش_سيرتش_فوزي_سيرتش` | `nomad.api.search.Search.fuzzy_search` | دالة |
| `نوماد_ابي_سيستيم_سيستيم` | `nomad.api.system.System` | دالة |
| `نوماد_ابي_سيستيم_سيستيم_ريكونسيل_سوماريس` | `nomad.api.system.System.reconcile_summaries` | دالة |
| `نوماد_ابي_سيستيم_سيستيم_ينيتيات_جارباج_كوليكتيون` | `nomad.api.system.System.initiate_garbage_collection` | دالة |
| `نوماد_ابي_سينتينيل_سينتينيل` | `nomad.api.sentinel.Sentinel` | دالة |
| `نوماد_ابي_سينتينيل_سينتينيل_إنشاء_بوليسي` | `nomad.api.sentinel.Sentinel.create_policy` | دالة |
| `نوماد_ابي_سينتينيل_سينتينيل_احذف_بوليسي` | `nomad.api.sentinel.Sentinel.delete_policy` | دالة |
| `نوماد_ابي_سينتينيل_سينتينيل_جلب_بوليسي` | `nomad.api.sentinel.Sentinel.get_policy` | دالة |
| `نوماد_ابي_سينتينيل_سينتينيل_جلب_بوليسيس` | `nomad.api.sentinel.Sentinel.get_policies` | دالة |
| `نوماد_ابي_سينتينيل_سينتينيل_حدّث_بوليسي` | `nomad.api.sentinel.Sentinel.update_policy` | دالة |
| `نوماد_ابي_فاريابل_فاريابل` | `nomad.api.variable.Variable` | دالة |
| `نوماد_ابي_فاريابل_فاريابل_إنشاء_فاريابل` | `nomad.api.variable.Variable.create_variable` | دالة |
| `نوماد_ابي_فاريابل_فاريابل_احذف_فاريابل` | `nomad.api.variable.Variable.delete_variable` | دالة |
| `نوماد_ابي_فاريابل_فاريابل_جلب_فاريابل` | `nomad.api.variable.Variable.get_variable` | دالة |
| `نوماد_ابي_فاريابليس_فاريابليس` | `nomad.api.variables.Variables` | دالة |
| `نوماد_ابي_فاريابليس_فاريابليس_جلب_فاريابليس` | `nomad.api.variables.Variables.get_variables` | دالة |
| `نوماد_ابي_فاليدات_فاليدات` | `nomad.api.validate.Validate` | دالة |
| `نوماد_ابي_فاليدات_فاليدات_فاليدات_جوب` | `nomad.api.validate.Validate.validate_job` | دالة |
| `نوماد_ابي_كلينت_إحصاءات` | `nomad.api.client.stats` | دالة |
| `نوماد_ابي_كلينت_إحصاءات_اقرأ_إحصاءات` | `nomad.api.client.stats.read_stats` | دالة |
| `نوماد_ابي_كلينت_اقرأ_عند` | `nomad.api.client.read_at` | دالة |
| `نوماد_ابي_كلينت_اقرأ_عند_اقرأ_ملف_وفسيت` | `nomad.api.client.read_at.read_file_offset` | دالة |
| `نوماد_ابي_كلينت_الوكاتيون` | `nomad.api.client.allocation` | دالة |
| `نوماد_ابي_كلينت_الوكاتيون_اقرأ_الوكاتيون_إحصاءات` | `nomad.api.client.allocation.read_allocation_stats` | دالة |
| `نوماد_ابي_كلينت_الوكاتيون_ريستارت_الوكاتيون` | `nomad.api.client.allocation.restart_allocation` | دالة |
| `نوماد_ابي_كلينت_الوكاتيون_سيجنال_الوكاتيون` | `nomad.api.client.allocation.signal_allocation` | دالة |
| `نوماد_ابي_كلينت_تدفق_لوجس` | `nomad.api.client.stream_logs` | دالة |
| `نوماد_ابي_كلينت_تدفق_لوجس_تدفق` | `nomad.api.client.stream_logs.stream` | دالة |
| `نوماد_ابي_كلينت_تدفق_ملف` | `nomad.api.client.stream_file` | دالة |
| `نوماد_ابي_كلينت_تدفق_ملف_تدفق` | `nomad.api.client.stream_file.stream` | دالة |
| `نوماد_ابي_كلينت_جك_الوكاتيون` | `nomad.api.client.gc_allocation` | دالة |
| `نوماد_ابي_كلينت_جك_الوكاتيون_جارباج_كوليكت` | `nomad.api.client.gc_allocation.garbage_collect` | دالة |
| `نوماد_ابي_كلينت_جك_كل_الوكاتيونس` | `nomad.api.client.gc_all_allocations` | دالة |
| `نوماد_ابي_كلينت_جك_كل_الوكاتيونس_جارباج_كوليكت` | `nomad.api.client.gc_all_allocations.garbage_collect` | دالة |
| `نوماد_ابي_كلينت_حالة` | `nomad.api.client.stat` | دالة |
| `نوماد_ابي_كلينت_حالة_حالة_ملف` | `nomad.api.client.stat.stat_file` | دالة |
| `نوماد_ابي_كلينت_كات` | `nomad.api.client.cat` | دالة |
| `نوماد_ابي_كلينت_كات_اقرأ_ملف` | `nomad.api.client.cat.read_file` | دالة |
| `نوماد_ابي_كلينت_كلينت` | `nomad.api.client.Client` | دالة |
| `نوماد_ابي_كلينت_لس` | `nomad.api.client.ls` | دالة |
| `نوماد_ابي_كلينت_لس_قائمة_فيليس` | `nomad.api.client.ls.list_files` | دالة |
| `نوماد_ابي_ميتريكس_ميتريكس` | `nomad.api.metrics.Metrics` | دالة |
| `نوماد_ابي_ميتريكس_ميتريكس_جلب_ميتريكس` | `nomad.api.metrics.Metrics.get_metrics` | دالة |
| `نوماد_ابي_ناميسباسيس_ناميسباسيس` | `nomad.api.namespaces.Namespaces` | دالة |
| `نوماد_ابي_ناميسباسيس_ناميسباسيس_جلب_ناميسباسيس` | `nomad.api.namespaces.Namespaces.get_namespaces` | دالة |
| `نوماد_ابي_ناميسباك_ناميسباك` | `nomad.api.namespace.Namespace` | دالة |
| `نوماد_ابي_ناميسباك_ناميسباك_إنشاء_ناميسباك` | `nomad.api.namespace.Namespace.create_namespace` | دالة |
| `نوماد_ابي_ناميسباك_ناميسباك_احذف_ناميسباك` | `nomad.api.namespace.Namespace.delete_namespace` | دالة |
| `نوماد_ابي_ناميسباك_ناميسباك_جلب_ناميسباك` | `nomad.api.namespace.Namespace.get_namespace` | دالة |
| `نوماد_ابي_ناميسباك_ناميسباك_حدّث_ناميسباك` | `nomad.api.namespace.Namespace.update_namespace` | دالة |
| `نوماد_ابي_نود_نود` | `nomad.api.node.Node` | دالة |
| `نوماد_ابي_نود_نود_بورج_نود` | `nomad.api.node.Node.purge_node` | دالة |
| `نوماد_ابي_نود_نود_جلب_الوكاتيونس` | `nomad.api.node.Node.get_allocations` | دالة |
| `نوماد_ابي_نود_نود_جلب_نود` | `nomad.api.node.Node.get_node` | دالة |
| `نوماد_ابي_نود_نود_درين_نود` | `nomad.api.node.Node.drain_node` | دالة |
| `نوماد_ابي_نود_نود_درين_نود_ويث_سبيك` | `nomad.api.node.Node.drain_node_with_spec` | دالة |
| `نوماد_ابي_نود_نود_يفالوات_نود` | `nomad.api.node.Node.evaluate_node` | دالة |
| `نوماد_ابي_نود_نود_يليجيبل_نود` | `nomad.api.node.Node.eligible_node` | دالة |
| `نوماد_ابي_نوديس_نوديس` | `nomad.api.nodes.Nodes` | دالة |
| `نوماد_ابي_نوديس_نوديس_جلب_نوديس` | `nomad.api.nodes.Nodes.get_nodes` | دالة |
| `نوماد_ابي_وبيراتور_وبيراتور` | `nomad.api.operator.Operator` | دالة |
| `نوماد_ابي_وبيراتور_وبيراتور_احذف_بير` | `nomad.api.operator.Operator.delete_peer` | دالة |
| `نوماد_ابي_وبيراتور_وبيراتور_جلب_كونفيجوراتيون` | `nomad.api.operator.Operator.get_configuration` | دالة |
| `نوماد_ابي_يفالواتيون_يفالواتيون` | `nomad.api.evaluation.Evaluation` | دالة |
| `نوماد_ابي_يفالواتيون_يفالواتيون_جلب_الوكاتيونس` | `nomad.api.evaluation.Evaluation.get_allocations` | دالة |
| `نوماد_ابي_يفالواتيون_يفالواتيون_جلب_يفالواتيون` | `nomad.api.evaluation.Evaluation.get_evaluation` | دالة |
| `نوماد_ابي_يفالواتيونس_يفالواتيونس` | `nomad.api.evaluations.Evaluations` | دالة |
| `نوماد_ابي_يفالواتيونس_يفالواتيونس_جلب_يفالواتيونس` | `nomad.api.evaluations.Evaluations.get_evaluations` | دالة |
| `نوماد_ابي_يفينت_تدفق` | `nomad.api.event.stream` | دالة |
| `نوماد_ابي_يفينت_تدفق_جلب_تدفق` | `nomad.api.event.stream.get_stream` | دالة |
| `نوماد_ابي_يفينت_يفينت` | `nomad.api.event.Event` | دالة |
| `نوماد_ابي_يكسيبتيونس_URL_نوت_اوثوريزيد_نوماد_استثناء` | `nomad.api.exceptions.URLNotAuthorizedNomadException` | دالة |
| `نوماد_ابي_يكسيبتيونس_URL_نوت_فاوند_نوماد_استثناء` | `nomad.api.exceptions.URLNotFoundNomadException` | دالة |
| `نوماد_ابي_يكسيبتيونس_أساس_نوماد_استثناء` | `nomad.api.exceptions.BaseNomadException` | دالة |
| `نوماد_ابي_يكسيبتيونس_باد_ريكويست_نوماد_استثناء` | `nomad.api.exceptions.BadRequestNomadException` | دالة |
| `نوماد_ابي_يكسيبتيونس_فاريابل_كونفليكت` | `nomad.api.exceptions.VariableConflict` | دالة |
| `نوماد_ابي_يكسيبتيونس_مهلة_نوماد_استثناء` | `nomad.api.exceptions.TimeoutNomadException` | دالة |
| `نوماد_ابي_يكسيبتيونس_ينفاليد_باراميتيرس` | `nomad.api.exceptions.InvalidParameters` | دالة |
| `نوماد_نوماد` | `nomad.Nomad` | دالة |
| `نوماد_نوماد_جلب_توكين` | `nomad.Nomad.get_token` | دالة |
| `نوماد_نوماد_جلب_ناميسباك` | `nomad.Nomad.get_namespace` | دالة |
| `نوماد_نوماد_جلب_وري` | `nomad.Nomad.get_uri` | دالة |
| `نوماد_ابي_أساس_ريكويستير_يندبوينت` | `nomad.api.base.Requester.ENDPOINT` | ثابت |
| `نوماد_ابي_اجينت_اجينت_يندبوينت` | `nomad.api.agent.Agent.ENDPOINT` | ثابت |
| `نوماد_ابي_اكل_اكل_يندبوينت` | `nomad.api.acl.Acl.ENDPOINT` | ثابت |
| `نوماد_ابي_الوكاتيون_الوكاتيون_يندبوينت` | `nomad.api.allocation.Allocation.ENDPOINT` | ثابت |
| `نوماد_ابي_الوكاتيونس_الوكاتيونس_يندبوينت` | `nomad.api.allocations.Allocations.ENDPOINT` | ثابت |
| `نوماد_ابي_جوب_جوب_يندبوينت` | `nomad.api.job.Job.ENDPOINT` | ثابت |
| `نوماد_ابي_جوبس_جوبس_يندبوينت` | `nomad.api.jobs.Jobs.ENDPOINT` | ثابت |
| `نوماد_ابي_ديبلويمينت_ديبلويمينت_يندبوينت` | `nomad.api.deployment.Deployment.ENDPOINT` | ثابت |
| `نوماد_ابي_ديبلويمينتس_ديبلويمينتس_يندبوينت` | `nomad.api.deployments.Deployments.ENDPOINT` | ثابت |
| `نوماد_ابي_ريجيونس_ريجيونس_يندبوينت` | `nomad.api.regions.Regions.ENDPOINT` | ثابت |
| `نوماد_ابي_ستاتوس_بيرس_يندبوينت` | `nomad.api.status.Peers.ENDPOINT` | ثابت |
| `نوماد_ابي_ستاتوس_ليدير_يندبوينت` | `nomad.api.status.Leader.ENDPOINT` | ثابت |
| `نوماد_ابي_سكالينج_سكالينج_يندبوينت` | `nomad.api.scaling.Scaling.ENDPOINT` | ثابت |
| `نوماد_ابي_سيرتش_سيرتش_يندبوينت` | `nomad.api.search.Search.ENDPOINT` | ثابت |
| `نوماد_ابي_سيستيم_سيستيم_يندبوينت` | `nomad.api.system.System.ENDPOINT` | ثابت |
| `نوماد_ابي_سينتينيل_سينتينيل_يندبوينت` | `nomad.api.sentinel.Sentinel.ENDPOINT` | ثابت |
| `نوماد_ابي_فاريابل_فاريابل_يندبوينت` | `nomad.api.variable.Variable.ENDPOINT` | ثابت |
| `نوماد_ابي_فاريابليس_فاريابليس_يندبوينت` | `nomad.api.variables.Variables.ENDPOINT` | ثابت |
| `نوماد_ابي_فاليدات_فاليدات_يندبوينت` | `nomad.api.validate.Validate.ENDPOINT` | ثابت |
| `نوماد_ابي_كلينت_إحصاءات_يندبوينت` | `nomad.api.client.stats.ENDPOINT` | ثابت |
| `نوماد_ابي_كلينت_اقرأ_عند_يندبوينت` | `nomad.api.client.read_at.ENDPOINT` | ثابت |
| `نوماد_ابي_كلينت_الوكاتيون_يندبوينت` | `nomad.api.client.allocation.ENDPOINT` | ثابت |
| `نوماد_ابي_كلينت_تدفق_لوجس_يندبوينت` | `nomad.api.client.stream_logs.ENDPOINT` | ثابت |
| `نوماد_ابي_كلينت_تدفق_ملف_يندبوينت` | `nomad.api.client.stream_file.ENDPOINT` | ثابت |
| `نوماد_ابي_كلينت_جك_الوكاتيون_يندبوينت` | `nomad.api.client.gc_allocation.ENDPOINT` | ثابت |
| `نوماد_ابي_كلينت_جك_كل_الوكاتيونس_يندبوينت` | `nomad.api.client.gc_all_allocations.ENDPOINT` | ثابت |
| `نوماد_ابي_كلينت_حالة_يندبوينت` | `nomad.api.client.stat.ENDPOINT` | ثابت |
| `نوماد_ابي_كلينت_كات_يندبوينت` | `nomad.api.client.cat.ENDPOINT` | ثابت |
| `نوماد_ابي_كلينت_لس_يندبوينت` | `nomad.api.client.ls.ENDPOINT` | ثابت |
| `نوماد_ابي_ميتريكس_ميتريكس_يندبوينت` | `nomad.api.metrics.Metrics.ENDPOINT` | ثابت |
| `نوماد_ابي_ناميسباسيس_ناميسباسيس_يندبوينت` | `nomad.api.namespaces.Namespaces.ENDPOINT` | ثابت |
| `نوماد_ابي_ناميسباك_ناميسباك_يندبوينت` | `nomad.api.namespace.Namespace.ENDPOINT` | ثابت |
| `نوماد_ابي_نود_نود_يندبوينت` | `nomad.api.node.Node.ENDPOINT` | ثابت |
| `نوماد_ابي_نوديس_نوديس_يندبوينت` | `nomad.api.nodes.Nodes.ENDPOINT` | ثابت |
| `نوماد_ابي_وبيراتور_وبيراتور_يندبوينت` | `nomad.api.operator.Operator.ENDPOINT` | ثابت |
| `نوماد_ابي_يفالواتيون_يفالواتيون_يندبوينت` | `nomad.api.evaluation.Evaluation.ENDPOINT` | ثابت |
| `نوماد_ابي_يفالواتيونس_يفالواتيونس_يندبوينت` | `nomad.api.evaluations.Evaluations.ENDPOINT` | ثابت |
| `نوماد_ابي_يفينت_تدفق_يندبوينت` | `nomad.api.event.stream.ENDPOINT` | ثابت |
