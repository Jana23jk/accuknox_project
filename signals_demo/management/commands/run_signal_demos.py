import time
import threading
from django.core.management.base import BaseCommand
from django.db import transaction
from signals_demo.models import MyModel


class Command(BaseCommand):
    help = "Runs three demo blocks to answer Django Signals questions."

    def handle(self, *args, **options):
        import sys
        try:
            sys.stdout.reconfigure(encoding='utf-8')
        except AttributeError:
            pass  # Fallback for environments where stdout cannot be reconfigured
        
        # ============================================================
        #   QUESTION 1 — Synchronous vs Asynchronous
        # ============================================================
        print("============================================================")
        print("  QUESTION 1 — Synchronous vs Asynchronous")
        print("============================================================")
        
        start = time.time()
        print(f"[Q1] Caller: about to save — time: {start:.3f}")
        
        # We can set an attribute or rely on name="q1_test" to identify it
        obj1 = MyModel(name="q1_test")
        obj1._test_q1 = True
        obj1.save()
        
        end = time.time()
        print(f"[Q1] Caller: save returned — time: {end:.3f}")
        print(f"[Q1] Total elapsed: {end - start:.2f}s → SYNCHRONOUS")
        print()

        # ============================================================
        #   QUESTION 2 — Same Thread?
        # ============================================================
        print("============================================================")
        print("  QUESTION 2 — Same Thread?")
        print("============================================================")
        
        caller_thread = threading.get_ident()
        print(f"[Q2] Caller thread id        : {caller_thread}")
        
        obj2 = MyModel(name="q2_test")
        obj2._test_q2 = True
        obj2.save()
        print()

        # ============================================================
        #   QUESTION 3 — Same Database Transaction?
        # ============================================================
        print("============================================================")
        print("  QUESTION 3 — Same Database Transaction?")
        print("============================================================")
        
        try:
            with transaction.atomic():
                obj3 = MyModel(name="q3_test")
                obj3._test_transaction = True
                obj3.save()
        except Exception as e:
            # Format exception caught to display clean text like 'Intentional rollback'
            clean_msg = str(e).replace("[Q3] ", "").split(" — ")[0]
            print(f"[Q3] Exception caught: {clean_msg}")
            
        count = MyModel.objects.filter(name="q3_test").count()
        print(f"[Q3] Objects with name='q3_test' in DB after rollback: {count}")
        print()
