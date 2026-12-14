"""مولّد تلقائياً — مكتبة nomad لـ APL.

مكتبة nomad للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nomad، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NOMAD_FUNCS = {
    "نوماد_ابي_أساس_ريكويستير": "nomad.api.base.Requester",
    "نوماد_ابي_أساس_ريكويستير_ريكويست": "nomad.api.base.Requester.request",
    "نوماد_ابي_اجينت_اجينت": "nomad.api.agent.Agent",
    "نوماد_ابي_اجينت_اجينت_اربط_اجينت": "nomad.api.agent.Agent.join_agent",
    "نوماد_ابي_اجينت_اجينت_جلب_اجينت": "nomad.api.agent.Agent.get_agent",
    "نوماد_ابي_اجينت_اجينت_جلب_سيرفيرس": "nomad.api.agent.Agent.get_servers",
    "نوماد_ابي_اجينت_اجينت_جلب_ميمبيرس": "nomad.api.agent.Agent.get_members",
    "نوماد_ابي_اجينت_اجينت_حدّث_سيرفيرس": "nomad.api.agent.Agent.update_servers",
    "نوماد_ابي_اجينت_اجينت_فورك_ليف": "nomad.api.agent.Agent.force_leave",
    "نوماد_ابي_اكل_اكل": "nomad.api.acl.Acl",
    "نوماد_ابي_اكل_اكل_إنشاء_بوليسي": "nomad.api.acl.Acl.create_policy",
    "نوماد_ابي_اكل_اكل_إنشاء_توكين": "nomad.api.acl.Acl.create_token",
    "نوماد_ابي_اكل_اكل_احذف_بوليسي": "nomad.api.acl.Acl.delete_policy",
    "نوماد_ابي_اكل_اكل_احذف_توكين": "nomad.api.acl.Acl.delete_token",
    "نوماد_ابي_اكل_اكل_جلب_بوليسي": "nomad.api.acl.Acl.get_policy",
    "نوماد_ابي_اكل_اكل_جلب_بوليسيس": "nomad.api.acl.Acl.get_policies",
    "نوماد_ابي_اكل_اكل_جلب_توكين": "nomad.api.acl.Acl.get_token",
    "نوماد_ابي_اكل_اكل_جلب_توكينس": "nomad.api.acl.Acl.get_tokens",
    "نوماد_ابي_اكل_اكل_جلب_سيلف_توكين": "nomad.api.acl.Acl.get_self_token",
    "نوماد_ابي_اكل_اكل_جينيرات_بوتستراب": "nomad.api.acl.Acl.generate_bootstrap",
    "نوماد_ابي_اكل_اكل_حدّث_بوليسي": "nomad.api.acl.Acl.update_policy",
    "نوماد_ابي_اكل_اكل_حدّث_توكين": "nomad.api.acl.Acl.update_token",
    "نوماد_ابي_الوكاتيون_الوكاتيون": "nomad.api.allocation.Allocation",
    "نوماد_ابي_الوكاتيون_الوكاتيون_إيقاف_الوكاتيون": "nomad.api.allocation.Allocation.stop_allocation",
    "نوماد_ابي_الوكاتيون_الوكاتيون_جلب_الوكاتيون": "nomad.api.allocation.Allocation.get_allocation",
    "نوماد_ابي_الوكاتيونس_الوكاتيونس": "nomad.api.allocations.Allocations",
    "نوماد_ابي_الوكاتيونس_الوكاتيونس_جلب_الوكاتيونس": "nomad.api.allocations.Allocations.get_allocations",
    "نوماد_ابي_جوب_جوب": "nomad.api.job.Job",
    "نوماد_ابي_جوب_جوب_بلان_جوب": "nomad.api.job.Job.plan_job",
    "نوماد_ابي_جوب_جوب_بيريوديك_جوب": "nomad.api.job.Job.periodic_job",
    "نوماد_ابي_جوب_جوب_جلب_الوكاتيونس": "nomad.api.job.Job.get_allocations",
    "نوماد_ابي_جوب_جوب_جلب_جوب": "nomad.api.job.Job.get_job",
    "نوماد_ابي_جوب_جوب_جلب_ديبلويمينت": "nomad.api.job.Job.get_deployment",
    "نوماد_ابي_جوب_جوب_جلب_ديبلويمينتس": "nomad.api.job.Job.get_deployments",
    "نوماد_ابي_جوب_جوب_جلب_سوماري": "nomad.api.job.Job.get_summary",
    "نوماد_ابي_جوب_جوب_جلب_فيرسيونس": "nomad.api.job.Job.get_versions",
    "نوماد_ابي_جوب_جوب_جلب_يفالواتيونس": "nomad.api.job.Job.get_evaluations",
    "نوماد_ابي_جوب_جوب_ديريجيستير_جوب": "nomad.api.job.Job.deregister_job",
    "نوماد_ابي_جوب_جوب_ديسباتش_جوب": "nomad.api.job.Job.dispatch_job",
    "نوماد_ابي_جوب_جوب_ريجيستير_جوب": "nomad.api.job.Job.register_job",
    "نوماد_ابي_جوب_جوب_ريفيرت_جوب": "nomad.api.job.Job.revert_job",
    "نوماد_ابي_جوب_جوب_ستابل_جوب": "nomad.api.job.Job.stable_job",
    "نوماد_ابي_جوب_جوب_يفالوات_جوب": "nomad.api.job.Job.evaluate_job",
    "نوماد_ابي_جوبس_جوبس": "nomad.api.jobs.Jobs",
    "نوماد_ابي_جوبس_جوبس_بارس": "nomad.api.jobs.Jobs.parse",
    "نوماد_ابي_جوبس_جوبس_جلب_جوبس": "nomad.api.jobs.Jobs.get_jobs",
    "نوماد_ابي_جوبس_جوبس_ريجيستير_جوب": "nomad.api.jobs.Jobs.register_job",
    "نوماد_ابي_ديبلويمينت_ديبلويمينت": "nomad.api.deployment.Deployment",
    "نوماد_ابي_ديبلويمينت_ديبلويمينت_باوس_ديبلويمينت": "nomad.api.deployment.Deployment.pause_deployment",
    "نوماد_ابي_ديبلويمينت_ديبلويمينت_بروموت_ديبلويمينت_جراوبس": "nomad.api.deployment.Deployment.promote_deployment_groups",
    "نوماد_ابي_ديبلويمينت_ديبلويمينت_بروموت_ديبلويمينت_كل": "nomad.api.deployment.Deployment.promote_deployment_all",
    "نوماد_ابي_ديبلويمينت_ديبلويمينت_جلب_ديبلويمينت": "nomad.api.deployment.Deployment.get_deployment",
    "نوماد_ابي_ديبلويمينت_ديبلويمينت_جلب_ديبلويمينت_الوكاتيونس": "nomad.api.deployment.Deployment.get_deployment_allocations",
    "نوماد_ابي_ديبلويمينت_ديبلويمينت_ديبلويمينت_الوكاتيون_هيلث": "nomad.api.deployment.Deployment.deployment_allocation_health",
    "نوماد_ابي_ديبلويمينت_ديبلويمينت_فيل_ديبلويمينت": "nomad.api.deployment.Deployment.fail_deployment",
    "نوماد_ابي_ديبلويمينتس_ديبلويمينتس": "nomad.api.deployments.Deployments",
    "نوماد_ابي_ديبلويمينتس_ديبلويمينتس_جلب_ديبلويمينتس": "nomad.api.deployments.Deployments.get_deployments",
    "نوماد_ابي_ريجيونس_ريجيونس": "nomad.api.regions.Regions",
    "نوماد_ابي_ريجيونس_ريجيونس_جلب_ريجيونس": "nomad.api.regions.Regions.get_regions",
    "نوماد_ابي_ستاتوس_بيرس": "nomad.api.status.Peers",
    "نوماد_ابي_ستاتوس_بيرس_جلب_بيرس": "nomad.api.status.Peers.get_peers",
    "نوماد_ابي_ستاتوس_ستاتوس": "nomad.api.status.Status",
    "نوماد_ابي_ستاتوس_ليدير": "nomad.api.status.Leader",
    "نوماد_ابي_ستاتوس_ليدير_جلب_ليدير": "nomad.api.status.Leader.get_leader",
    "نوماد_ابي_سكالينج_سكالينج": "nomad.api.scaling.Scaling",
    "نوماد_ابي_سكالينج_سكالينج_جلب_سكالينج_بوليسي": "nomad.api.scaling.Scaling.get_scaling_policy",
    "نوماد_ابي_سكالينج_سكالينج_جلب_سكالينج_بوليسيس": "nomad.api.scaling.Scaling.get_scaling_policies",
    "نوماد_ابي_سيرتش_سيرتش": "nomad.api.search.Search",
    "نوماد_ابي_سيرتش_سيرتش_سيرتش": "nomad.api.search.Search.search",
    "نوماد_ابي_سيرتش_سيرتش_فوزي_سيرتش": "nomad.api.search.Search.fuzzy_search",
    "نوماد_ابي_سيستيم_سيستيم": "nomad.api.system.System",
    "نوماد_ابي_سيستيم_سيستيم_ريكونسيل_سوماريس": "nomad.api.system.System.reconcile_summaries",
    "نوماد_ابي_سيستيم_سيستيم_ينيتيات_جارباج_كوليكتيون": "nomad.api.system.System.initiate_garbage_collection",
    "نوماد_ابي_سينتينيل_سينتينيل": "nomad.api.sentinel.Sentinel",
    "نوماد_ابي_سينتينيل_سينتينيل_إنشاء_بوليسي": "nomad.api.sentinel.Sentinel.create_policy",
    "نوماد_ابي_سينتينيل_سينتينيل_احذف_بوليسي": "nomad.api.sentinel.Sentinel.delete_policy",
    "نوماد_ابي_سينتينيل_سينتينيل_جلب_بوليسي": "nomad.api.sentinel.Sentinel.get_policy",
    "نوماد_ابي_سينتينيل_سينتينيل_جلب_بوليسيس": "nomad.api.sentinel.Sentinel.get_policies",
    "نوماد_ابي_سينتينيل_سينتينيل_حدّث_بوليسي": "nomad.api.sentinel.Sentinel.update_policy",
    "نوماد_ابي_فاريابل_فاريابل": "nomad.api.variable.Variable",
    "نوماد_ابي_فاريابل_فاريابل_إنشاء_فاريابل": "nomad.api.variable.Variable.create_variable",
    "نوماد_ابي_فاريابل_فاريابل_احذف_فاريابل": "nomad.api.variable.Variable.delete_variable",
    "نوماد_ابي_فاريابل_فاريابل_جلب_فاريابل": "nomad.api.variable.Variable.get_variable",
    "نوماد_ابي_فاريابليس_فاريابليس": "nomad.api.variables.Variables",
    "نوماد_ابي_فاريابليس_فاريابليس_جلب_فاريابليس": "nomad.api.variables.Variables.get_variables",
    "نوماد_ابي_فاليدات_فاليدات": "nomad.api.validate.Validate",
    "نوماد_ابي_فاليدات_فاليدات_فاليدات_جوب": "nomad.api.validate.Validate.validate_job",
    "نوماد_ابي_كلينت_إحصاءات": "nomad.api.client.stats",
    "نوماد_ابي_كلينت_إحصاءات_اقرأ_إحصاءات": "nomad.api.client.stats.read_stats",
    "نوماد_ابي_كلينت_اقرأ_عند": "nomad.api.client.read_at",
    "نوماد_ابي_كلينت_اقرأ_عند_اقرأ_ملف_وفسيت": "nomad.api.client.read_at.read_file_offset",
    "نوماد_ابي_كلينت_الوكاتيون": "nomad.api.client.allocation",
    "نوماد_ابي_كلينت_الوكاتيون_اقرأ_الوكاتيون_إحصاءات": "nomad.api.client.allocation.read_allocation_stats",
    "نوماد_ابي_كلينت_الوكاتيون_ريستارت_الوكاتيون": "nomad.api.client.allocation.restart_allocation",
    "نوماد_ابي_كلينت_الوكاتيون_سيجنال_الوكاتيون": "nomad.api.client.allocation.signal_allocation",
    "نوماد_ابي_كلينت_تدفق_لوجس": "nomad.api.client.stream_logs",
    "نوماد_ابي_كلينت_تدفق_لوجس_تدفق": "nomad.api.client.stream_logs.stream",
    "نوماد_ابي_كلينت_تدفق_ملف": "nomad.api.client.stream_file",
    "نوماد_ابي_كلينت_تدفق_ملف_تدفق": "nomad.api.client.stream_file.stream",
    "نوماد_ابي_كلينت_جك_الوكاتيون": "nomad.api.client.gc_allocation",
    "نوماد_ابي_كلينت_جك_الوكاتيون_جارباج_كوليكت": "nomad.api.client.gc_allocation.garbage_collect",
    "نوماد_ابي_كلينت_جك_كل_الوكاتيونس": "nomad.api.client.gc_all_allocations",
    "نوماد_ابي_كلينت_جك_كل_الوكاتيونس_جارباج_كوليكت": "nomad.api.client.gc_all_allocations.garbage_collect",
    "نوماد_ابي_كلينت_حالة": "nomad.api.client.stat",
    "نوماد_ابي_كلينت_حالة_حالة_ملف": "nomad.api.client.stat.stat_file",
    "نوماد_ابي_كلينت_كات": "nomad.api.client.cat",
    "نوماد_ابي_كلينت_كات_اقرأ_ملف": "nomad.api.client.cat.read_file",
    "نوماد_ابي_كلينت_كلينت": "nomad.api.client.Client",
    "نوماد_ابي_كلينت_لس": "nomad.api.client.ls",
    "نوماد_ابي_كلينت_لس_قائمة_فيليس": "nomad.api.client.ls.list_files",
    "نوماد_ابي_ميتريكس_ميتريكس": "nomad.api.metrics.Metrics",
    "نوماد_ابي_ميتريكس_ميتريكس_جلب_ميتريكس": "nomad.api.metrics.Metrics.get_metrics",
    "نوماد_ابي_ناميسباسيس_ناميسباسيس": "nomad.api.namespaces.Namespaces",
    "نوماد_ابي_ناميسباسيس_ناميسباسيس_جلب_ناميسباسيس": "nomad.api.namespaces.Namespaces.get_namespaces",
    "نوماد_ابي_ناميسباك_ناميسباك": "nomad.api.namespace.Namespace",
    "نوماد_ابي_ناميسباك_ناميسباك_إنشاء_ناميسباك": "nomad.api.namespace.Namespace.create_namespace",
    "نوماد_ابي_ناميسباك_ناميسباك_احذف_ناميسباك": "nomad.api.namespace.Namespace.delete_namespace",
    "نوماد_ابي_ناميسباك_ناميسباك_جلب_ناميسباك": "nomad.api.namespace.Namespace.get_namespace",
    "نوماد_ابي_ناميسباك_ناميسباك_حدّث_ناميسباك": "nomad.api.namespace.Namespace.update_namespace",
    "نوماد_ابي_نود_نود": "nomad.api.node.Node",
    "نوماد_ابي_نود_نود_بورج_نود": "nomad.api.node.Node.purge_node",
    "نوماد_ابي_نود_نود_جلب_الوكاتيونس": "nomad.api.node.Node.get_allocations",
    "نوماد_ابي_نود_نود_جلب_نود": "nomad.api.node.Node.get_node",
    "نوماد_ابي_نود_نود_درين_نود": "nomad.api.node.Node.drain_node",
    "نوماد_ابي_نود_نود_درين_نود_ويث_سبيك": "nomad.api.node.Node.drain_node_with_spec",
    "نوماد_ابي_نود_نود_يفالوات_نود": "nomad.api.node.Node.evaluate_node",
    "نوماد_ابي_نود_نود_يليجيبل_نود": "nomad.api.node.Node.eligible_node",
    "نوماد_ابي_نوديس_نوديس": "nomad.api.nodes.Nodes",
    "نوماد_ابي_نوديس_نوديس_جلب_نوديس": "nomad.api.nodes.Nodes.get_nodes",
    "نوماد_ابي_وبيراتور_وبيراتور": "nomad.api.operator.Operator",
    "نوماد_ابي_وبيراتور_وبيراتور_احذف_بير": "nomad.api.operator.Operator.delete_peer",
    "نوماد_ابي_وبيراتور_وبيراتور_جلب_كونفيجوراتيون": "nomad.api.operator.Operator.get_configuration",
    "نوماد_ابي_يفالواتيون_يفالواتيون": "nomad.api.evaluation.Evaluation",
    "نوماد_ابي_يفالواتيون_يفالواتيون_جلب_الوكاتيونس": "nomad.api.evaluation.Evaluation.get_allocations",
    "نوماد_ابي_يفالواتيون_يفالواتيون_جلب_يفالواتيون": "nomad.api.evaluation.Evaluation.get_evaluation",
    "نوماد_ابي_يفالواتيونس_يفالواتيونس": "nomad.api.evaluations.Evaluations",
    "نوماد_ابي_يفالواتيونس_يفالواتيونس_جلب_يفالواتيونس": "nomad.api.evaluations.Evaluations.get_evaluations",
    "نوماد_ابي_يفينت_تدفق": "nomad.api.event.stream",
    "نوماد_ابي_يفينت_تدفق_جلب_تدفق": "nomad.api.event.stream.get_stream",
    "نوماد_ابي_يفينت_يفينت": "nomad.api.event.Event",
    "نوماد_ابي_يكسيبتيونس_URL_نوت_اوثوريزيد_نوماد_استثناء": "nomad.api.exceptions.URLNotAuthorizedNomadException",
    "نوماد_ابي_يكسيبتيونس_URL_نوت_فاوند_نوماد_استثناء": "nomad.api.exceptions.URLNotFoundNomadException",
    "نوماد_ابي_يكسيبتيونس_أساس_نوماد_استثناء": "nomad.api.exceptions.BaseNomadException",
    "نوماد_ابي_يكسيبتيونس_باد_ريكويست_نوماد_استثناء": "nomad.api.exceptions.BadRequestNomadException",
    "نوماد_ابي_يكسيبتيونس_فاريابل_كونفليكت": "nomad.api.exceptions.VariableConflict",
    "نوماد_ابي_يكسيبتيونس_مهلة_نوماد_استثناء": "nomad.api.exceptions.TimeoutNomadException",
    "نوماد_ابي_يكسيبتيونس_ينفاليد_باراميتيرس": "nomad.api.exceptions.InvalidParameters",
    "نوماد_نوماد": "nomad.Nomad",
    "نوماد_نوماد_جلب_توكين": "nomad.Nomad.get_token",
    "نوماد_نوماد_جلب_ناميسباك": "nomad.Nomad.get_namespace",
    "نوماد_نوماد_جلب_وري": "nomad.Nomad.get_uri",
}

NOMAD_CONSTS = {
    "نوماد_ابي_أساس_ريكويستير_يندبوينت": "nomad.api.base.Requester.ENDPOINT",
    "نوماد_ابي_اجينت_اجينت_يندبوينت": "nomad.api.agent.Agent.ENDPOINT",
    "نوماد_ابي_اكل_اكل_يندبوينت": "nomad.api.acl.Acl.ENDPOINT",
    "نوماد_ابي_الوكاتيون_الوكاتيون_يندبوينت": "nomad.api.allocation.Allocation.ENDPOINT",
    "نوماد_ابي_الوكاتيونس_الوكاتيونس_يندبوينت": "nomad.api.allocations.Allocations.ENDPOINT",
    "نوماد_ابي_جوب_جوب_يندبوينت": "nomad.api.job.Job.ENDPOINT",
    "نوماد_ابي_جوبس_جوبس_يندبوينت": "nomad.api.jobs.Jobs.ENDPOINT",
    "نوماد_ابي_ديبلويمينت_ديبلويمينت_يندبوينت": "nomad.api.deployment.Deployment.ENDPOINT",
    "نوماد_ابي_ديبلويمينتس_ديبلويمينتس_يندبوينت": "nomad.api.deployments.Deployments.ENDPOINT",
    "نوماد_ابي_ريجيونس_ريجيونس_يندبوينت": "nomad.api.regions.Regions.ENDPOINT",
    "نوماد_ابي_ستاتوس_بيرس_يندبوينت": "nomad.api.status.Peers.ENDPOINT",
    "نوماد_ابي_ستاتوس_ليدير_يندبوينت": "nomad.api.status.Leader.ENDPOINT",
    "نوماد_ابي_سكالينج_سكالينج_يندبوينت": "nomad.api.scaling.Scaling.ENDPOINT",
    "نوماد_ابي_سيرتش_سيرتش_يندبوينت": "nomad.api.search.Search.ENDPOINT",
    "نوماد_ابي_سيستيم_سيستيم_يندبوينت": "nomad.api.system.System.ENDPOINT",
    "نوماد_ابي_سينتينيل_سينتينيل_يندبوينت": "nomad.api.sentinel.Sentinel.ENDPOINT",
    "نوماد_ابي_فاريابل_فاريابل_يندبوينت": "nomad.api.variable.Variable.ENDPOINT",
    "نوماد_ابي_فاريابليس_فاريابليس_يندبوينت": "nomad.api.variables.Variables.ENDPOINT",
    "نوماد_ابي_فاليدات_فاليدات_يندبوينت": "nomad.api.validate.Validate.ENDPOINT",
    "نوماد_ابي_كلينت_إحصاءات_يندبوينت": "nomad.api.client.stats.ENDPOINT",
    "نوماد_ابي_كلينت_اقرأ_عند_يندبوينت": "nomad.api.client.read_at.ENDPOINT",
    "نوماد_ابي_كلينت_الوكاتيون_يندبوينت": "nomad.api.client.allocation.ENDPOINT",
    "نوماد_ابي_كلينت_تدفق_لوجس_يندبوينت": "nomad.api.client.stream_logs.ENDPOINT",
    "نوماد_ابي_كلينت_تدفق_ملف_يندبوينت": "nomad.api.client.stream_file.ENDPOINT",
    "نوماد_ابي_كلينت_جك_الوكاتيون_يندبوينت": "nomad.api.client.gc_allocation.ENDPOINT",
    "نوماد_ابي_كلينت_جك_كل_الوكاتيونس_يندبوينت": "nomad.api.client.gc_all_allocations.ENDPOINT",
    "نوماد_ابي_كلينت_حالة_يندبوينت": "nomad.api.client.stat.ENDPOINT",
    "نوماد_ابي_كلينت_كات_يندبوينت": "nomad.api.client.cat.ENDPOINT",
    "نوماد_ابي_كلينت_لس_يندبوينت": "nomad.api.client.ls.ENDPOINT",
    "نوماد_ابي_ميتريكس_ميتريكس_يندبوينت": "nomad.api.metrics.Metrics.ENDPOINT",
    "نوماد_ابي_ناميسباسيس_ناميسباسيس_يندبوينت": "nomad.api.namespaces.Namespaces.ENDPOINT",
    "نوماد_ابي_ناميسباك_ناميسباك_يندبوينت": "nomad.api.namespace.Namespace.ENDPOINT",
    "نوماد_ابي_نود_نود_يندبوينت": "nomad.api.node.Node.ENDPOINT",
    "نوماد_ابي_نوديس_نوديس_يندبوينت": "nomad.api.nodes.Nodes.ENDPOINT",
    "نوماد_ابي_وبيراتور_وبيراتور_يندبوينت": "nomad.api.operator.Operator.ENDPOINT",
    "نوماد_ابي_يفالواتيون_يفالواتيون_يندبوينت": "nomad.api.evaluation.Evaluation.ENDPOINT",
    "نوماد_ابي_يفالواتيونس_يفالواتيونس_يندبوينت": "nomad.api.evaluations.Evaluations.ENDPOINT",
    "نوماد_ابي_يفينت_تدفق_يندبوينت": "nomad.api.event.stream.ENDPOINT",
}

IMPORT_MODULES = ['nomad', 'nomad.api.acl', 'nomad.api.agent', 'nomad.api.allocation', 'nomad.api.allocations', 'nomad.api.base', 'nomad.api.client', 'nomad.api.deployment', 'nomad.api.deployments', 'nomad.api.evaluation', 'nomad.api.evaluations', 'nomad.api.event', 'nomad.api.exceptions', 'nomad.api.job', 'nomad.api.jobs', 'nomad.api.metrics', 'nomad.api.namespace', 'nomad.api.namespaces', 'nomad.api.node', 'nomad.api.nodes', 'nomad.api.operator', 'nomad.api.regions', 'nomad.api.scaling', 'nomad.api.search', 'nomad.api.sentinel', 'nomad.api.status', 'nomad.api.system', 'nomad.api.validate', 'nomad.api.variable', 'nomad.api.variables']
IMPORT_CHECK = r"(?<![\w.])(?:nomad)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NOMAD_HELP = [
    "# nomad - مكتبة nomad للغة APL",
]

_NOMAD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nomad_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NOMAD_CONSTS:
        return NOMAD_CONSTS[word]
    if word in NOMAD_FUNCS:
        return NOMAD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NOMAD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NOMAD_TOKEN.sub(_nomad_replace, text)
