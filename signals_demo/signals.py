import time
import threading
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import MyModel


@receiver(post_save, sender=MyModel)
def q1_sync_proof_handler(sender, instance, created, **kwargs):
    # Only fires when created=True
    if created:
        # Check if this is the Q1 test specifically, or run it anyway.
        # Since it only runs on creation, we can run it.
        # Wait, does the Q2 or Q3 test trigger Q1's handler too?
        # Yes, since post_save fires for MyModel on all saves where created=True,
        # Q1's handler will run (and sleep 2 seconds) for Q2 and Q3 tests as well unless we check!
        # Ah! That's a very good catch! If Q1 handler sleeps on every MyModel.create(),
        # then the Q2 and Q3 tests will also be delayed by 2 seconds each!
        # To avoid sleeping during Q2 or Q3 tests (and to avoid cluttering their outputs),
        # we can check if it is part of the Q1 test by checking a flag on the instance or name,
        # e.g., instance.name == "q1_test" or getattr(instance, '_test_q1', False).
        # Wait! Let's look at the management command requirement:
        # BLOCK 1 calls: MyModel.objects.create(name="q1_test")
        # BLOCK 2 calls: MyModel.objects.create(name="q2_test")
        # BLOCK 3 calls: obj = MyModel(name="q3_test"); obj._test_transaction = True; obj.save()
        # So we can differentiate them by checking `instance.name` or custom attributes!
        # Let's check `instance.name == 'q1_test'` (or standard behavior) to only sleep and print Q1 stuff when it's the Q1 test.
        # Wait, the prompt says:
        # "HANDLER 1 — q1_sync_proof_handler:
        #   - Only fires when created=True
        #   - Print the current time before and after sleeping 2 seconds
        #   - Format: "[Q1] Signal handler START — time: {time}" ...
        #   - Purpose: proves signals are SYNCHRONOUS because the caller will be blocked for 2 seconds"
        # If HANDLER 1 prints "[Q1]..." on all saves, it would also print on Q2 and Q3 saves unless we restrict it.
        # Wait! In the expected output:
        # For Q1:
        # [Q1] Caller: about to save — time: 1234.000
        # [Q1] Signal handler START (will sleep 2s) — time: 1234.001
        # [Q1] Signal handler END                   — time: 1236.001
        # [Q1] Caller: save returned — time: 1236.001
        # [Q1] Total elapsed: 2.00s → SYNCHRONOUS
        # For Q2:
        # [Q2] Caller thread id        : 140382142697600
        # [Q2] Signal handler thread id : 140382142697600
        # Note that the expected output for Q2 does NOT show the Q1 handler prints!
        # And the expected output for Q3:
        # [Q3] Signal handler: object pk=3 visible inside handler (same txn)
        # [Q3] Exception caught: Intentional rollback
        # [Q3] Objects with name='q3_test' in DB after rollback: 0
        # This confirms that to match the expected output exactly, HANDLER 1 should only print/sleep when we are running the Q1 demo!
        # We can implement this perfectly by checking `instance.name == 'q1_test'` or `getattr(instance, '_test_q1', False)`.
        # Let's check both or specifically `instance.name == 'q1_test'`.
        if instance.name == 'q1_test' or getattr(instance, '_test_q1', False):
            start_time = time.time()
            print(f"[Q1] Signal handler START (will sleep 2s) — time: {start_time:.3f}")
            time.sleep(2)
            end_time = time.time()
            print(f"[Q1] Signal handler END                   — time: {end_time:.3f}")


@receiver(post_save, sender=MyModel)
def q2_thread_proof_handler(sender, instance, created, **kwargs):
    if created:
        if instance.name == 'q2_test' or getattr(instance, '_test_q2', False):
            print(f"[Q2] Signal handler thread id : {threading.get_ident()}")


@receiver(post_save, sender=MyModel)
def q3_transaction_proof_handler(sender, instance, created, **kwargs):
    if created and getattr(instance, '_test_transaction', False):
        print(f"[Q3] Signal handler: object pk={instance.pk} visible inside handler (same txn)")
        raise Exception("[Q3] Intentional rollback — proves signal is inside the same transaction")
